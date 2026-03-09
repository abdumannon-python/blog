from rest_framework import serializers
from .models import Post, Comment, Favorite, RecentlyViewed, Like
from accounts.serializers import UserSerializer

class CommentSerializer(serializers.ModelSerializer):
    """
    Kommentariya serializer
    """
    author = UserSerializer(read_only=True)
    
    class Meta:
        model = Comment
        fields = ('id', 'post', 'author', 'content', 'created_at', 'updated_at')
        read_only_fields = ('id', 'author', 'created_at', 'updated_at')


class PostListSerializer(serializers.ModelSerializer):
    """
    Postlar ro'yxati uchun serializer
    """
    author = UserSerializer(read_only=True)
    comments_count = serializers.SerializerMethodField()
    likes_count = serializers.SerializerMethodField()
    dislikes_count = serializers.SerializerMethodField()
    is_favorited = serializers.SerializerMethodField()
    
    class Meta:
        model = Post
        fields = ('id', 'author', 'title', 'content', 'image', 'view_count',
                 'comments_count', 'likes_count', 'dislikes_count', 
                 'is_favorited', 'created_at', 'updated_at')
        read_only_fields = ('id', 'author', 'view_count', 'created_at', 'updated_at')
    
    def get_comments_count(self, obj):
        return obj.comments.count()
    
    def get_likes_count(self, obj):
        return obj.reactions.filter(reaction=Like.LIKE).count()
    
    def get_dislikes_count(self, obj):
        return obj.reactions.filter(reaction=Like.DISLIKE).count()
    
    def get_is_favorited(self, obj):
        request = self.context.get('request')
        if request and request.user.is_authenticated:
            return Favorite.objects.filter(user=request.user, post=obj).exists()
        return False


class PostDetailSerializer(serializers.ModelSerializer):
    """
    Post batafsil ko'rish uchun serializer
    """
    author = UserSerializer(read_only=True)
    comments = CommentSerializer(many=True, read_only=True)
    comments_count = serializers.SerializerMethodField()
    likes_count = serializers.SerializerMethodField()
    dislikes_count = serializers.SerializerMethodField()
    is_favorited = serializers.SerializerMethodField()
    user_reaction = serializers.SerializerMethodField()
    
    class Meta:
        model = Post
        fields = ('id', 'author', 'title', 'content', 'image', 'view_count',
                 'comments', 'comments_count', 'likes_count', 'dislikes_count',
                 'is_favorited', 'user_reaction', 'created_at', 'updated_at')
        read_only_fields = ('id', 'author', 'view_count', 'created_at', 'updated_at')
    
    def get_comments_count(self, obj):
        return obj.comments.count()
    
    def get_likes_count(self, obj):
        return obj.reactions.filter(reaction=Like.LIKE).count()
    
    def get_dislikes_count(self, obj):
        return obj.reactions.filter(reaction=Like.DISLIKE).count()
    
    def get_is_favorited(self, obj):
        request = self.context.get('request')
        if request and request.user.is_authenticated:
            return Favorite.objects.filter(user=request.user, post=obj).exists()
        return False
    
    def get_user_reaction(self, obj):
        request = self.context.get('request')
        if request and request.user.is_authenticated:
            reaction = Like.objects.filter(user=request.user, post=obj).first()
            return reaction.reaction if reaction else None
        return None


class PostCreateUpdateSerializer(serializers.ModelSerializer):
    """
    Post yaratish va tahrirlash uchun serializer
    """
    class Meta:
        model = Post
        fields = ('id', 'title', 'content', 'image')
        read_only_fields = ('id',)


class FavoriteSerializer(serializers.ModelSerializer):
    """
    Sevimlilar serializer
    """
    post = PostListSerializer(read_only=True)
    
    class Meta:
        model = Favorite
        fields = ('id', 'post', 'created_at')
        read_only_fields = ('id', 'created_at')


class RecentlyViewedSerializer(serializers.ModelSerializer):
    """
    Oxirgi ko'rilganlar serializer
    """
    post = PostListSerializer(read_only=True)
    
    class Meta:
        model = RecentlyViewed
        fields = ('id', 'post', 'viewed_at')
        read_only_fields = ('id', 'viewed_at')


class LikeSerializer(serializers.ModelSerializer):
    """
    Like/Dislike serializer
    """
    class Meta:
        model = Like
        fields = ('id', 'reaction', 'created_at')
        read_only_fields = ('id', 'created_at')
