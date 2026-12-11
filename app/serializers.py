from rest_framework import serializers
from .models import Product



# Serialization: Django instances => Python data types => JSON, XML, etc.
# Deserialization: JSON, XML, etc. => Python data types => Django instances

class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = "__all__"