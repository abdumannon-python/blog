from rest_framework import generics, status, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticatedOrReadOnly, IsAuthenticated
from django.db.models import Q
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import filters
from .models import Post, Comment, Favorite, RecentlyViewed, Like
from .serializers import (
    PostListSerializer,
    PostDetailSerializer,
    PostCreateUpdateSerializer,
    CommentSerializer,
    FavoriteSerializer,
    RecentlyViewedSerializer,
    LikeSerializer
)
from .permissions import IsAuthorOrReadOnly, IsCommentAuthorOrReadOnly


class PostViewSet(viewsets.ModelViewSet):
    """
    Post ViewSet - CRUD operatsiyalari
    """
    queryset = Post.objects.filter(is_deleted=False)
    permission_classes = [IsAuthenticatedOrReadOnly, IsAuthorOrReadOnly]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['author']
    search_fields = ['title', 'content']
    ordering_fields = ['created_at', 'view_count']
    ordering = ['-created_at']
    
    def get_serializer_class(self):
        if self.action == 'list':
            return PostListSerializer
        elif self.action == 'retrieve':
            return PostDetailSerializer
        return PostCreateUpdateSerializer
    
    def perform_create(self, serializer):
        serializer.save(author=self.request.user)
    
    def retrieve(self, request, *args, **kwargs):
        instance = self.get_object()
        
        # View count oshirish
        instance.increment_view_count()
        
        # Oxirgi ko'rilganlar ro'yxatiga qo'shish
        if request.user.is_authenticated:
            RecentlyViewed.objects.update_or_create(
                user=request.user,
                post=instance
            )
            
            # Maksimal 10 ta oxirgi ko'rilgan saqlanadi
            user_recent_views = RecentlyViewed.objects.filter(user=request.user)
            if user_recent_views.count() > 10:
                # Eng eskisini o'chirish
                user_recent_views.last().delete()
        
        serializer = self.get_serializer(instance)
        return Response(serializer.data)
    
    def perform_destroy(self, instance):
        # Soft delete
        instance.is_deleted = True
        instance.save()
    
    @action(detail=True, methods=['post'], permission_classes=[IsAuthenticated])
    def favorite(self, request, pk=None):
        """
        Postni sevimlilarga qo'shish
        """
        post = self.get_object()
        favorite, created = Favorite.objects.get_or_create(
            user=request.user,
            post=post
        )
        
        if created:
            return Response(
                {'message': 'Post sevimlilarga qo\'shildi!'},
                status=status.HTTP_201_CREATED
            )
        else:
            return Response(
                {'message': 'Post allaqachon sevimlilarda!'},
                status=status.HTTP_200_OK
            )
    
    @action(detail=True, methods=['post'], permission_classes=[IsAuthenticated])
    def unfavorite(self, request, pk=None):
        """
        Postni sevimlilardan olib tashlash
        """
        post = self.get_object()
        try:
            favorite = Favorite.objects.get(user=request.user, post=post)
            favorite.delete()
            return Response(
                {'message': 'Post sevimlilardan olib tashlandi!'},
                status=status.HTTP_200_OK
            )
        except Favorite.DoesNotExist:
            return Response(
                {'message': 'Post sevimlilarda yo\'q!'},
                status=status.HTTP_404_NOT_FOUND
            )
    
    @action(detail=True, methods=['post'], permission_classes=[IsAuthenticated])
    def like(self, request, pk=None):
        """
        Postga like qo'yish
        """
        post = self.get_object()
        like_obj, created = Like.objects.update_or_create(
            user=request.user,
            post=post,
            defaults={'reaction': Like.LIKE}
        )
        
        return Response(
            {
                'message': 'Like qo\'yildi!',
                'likes_count': post.reactions.filter(reaction=Like.LIKE).count()
            },
            status=status.HTTP_200_OK
        )
    
    @action(detail=True, methods=['post'], permission_classes=[IsAuthenticated])
    def dislike(self, request, pk=None):
        """
        Postga dislike qo'yish
        """
        post = self.get_object()
        like_obj, created = Like.objects.update_or_create(
            user=request.user,
            post=post,
            defaults={'reaction': Like.DISLIKE}
        )
        
        return Response(
            {
                'message': 'Dislike qo\'yildi!',
                'dislikes_count': post.reactions.filter(reaction=Like.DISLIKE).count()
            },
            status=status.HTTP_200_OK
        )
    
    @action(detail=True, methods=['delete'], permission_classes=[IsAuthenticated])
    def remove_reaction(self, request, pk=None):
        """
        Like/Dislike ni olib tashlash
        """
        post = self.get_object()
        try:
            reaction = Like.objects.get(user=request.user, post=post)
            reaction.delete()
            return Response(
                {'message': 'Reakciya olib tashlandi!'},
                status=status.HTTP_200_OK
            )
        except Like.DoesNotExist:
            return Response(
                {'message': 'Reakciya topilmadi!'},
                status=status.HTTP_404_NOT_FOUND
            )


class CommentViewSet(viewsets.ModelViewSet):
    """
    Comment ViewSet - CRUD operatsiyalari
    """
    queryset = Comment.objects.all()
    serializer_class = CommentSerializer
    permission_classes = [IsAuthenticatedOrReadOnly, IsCommentAuthorOrReadOnly]
    
    def get_queryset(self):
        queryset = Comment.objects.all()
        post_id = self.request.query_params.get('post')
        if post_id:
            queryset = queryset.filter(post_id=post_id)
        return queryset
    
    def perform_create(self, serializer):
        serializer.save(author=self.request.user)


class FavoriteListView(generics.ListAPIView):
    """
    Sevimli postlar ro'yxati
    """
    serializer_class = FavoriteSerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        return Favorite.objects.filter(user=self.request.user)


class RecentlyViewedListView(generics.ListAPIView):
    """
    Oxirgi ko'rilgan postlar ro'yxati
    """
    serializer_class = RecentlyViewedSerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        return RecentlyViewed.objects.filter(user=self.request.user)[:10]
