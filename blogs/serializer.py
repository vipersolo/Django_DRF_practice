from rest_framework import serializers 
from .models import Blogs,Comments



class CommentsSerializers(serializers.ModelSerializer):
    class Meta:
        model = Comments
        fields = "__all__"

class BlogsSerializer(serializers.ModelSerializer):

    comments = CommentsSerializers(many=True,read_only=True)

    class Meta:
        model = Blogs
        fields = "__all__"