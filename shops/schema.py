import graphene
from graphene_django import DjangoObjectType
from .models import Shop

# --- Type ---
class ShopType(DjangoObjectType):
    email = graphene.List(graphene.String)
    phone = graphene.List(graphene.String)

    class Meta:
        model = Shop
        fields = ("id", "name", "address")

    def resolve_email(self, info):
        return self.email_list()

    def resolve_phone(self, info):
        return self.phone_list()

# Reading Data
class Query(graphene.ObjectType):
    all_shops = graphene.List(ShopType)
    shop      = graphene.Field(ShopType, id=graphene.Int(required=True))

    def resolve_all_shops(self, info):
        return Shop.objects.all()

    def resolve_shop(self, info, id):
        return Shop.objects.get(pk=id)

# Modifying Data
class CreateShop(graphene.Mutation):
    class Arguments:
        name    = graphene.String(required=True)
        email   = graphene.List(graphene.String, required=True)
        phone   = graphene.List(graphene.String, required=True)
        address = graphene.String(required=True)

    shop = graphene.Field(ShopType)

    def mutate(self, info, name, email, phone, address):
        s = Shop(name=name, email=",".join(email),
                 phone=",".join(phone), address=address)
        s.save()
        return CreateShop(shop=s)

class UpdateShop(graphene.Mutation):
    class Arguments:
        id      = graphene.Int(required=True)
        name    = graphene.String()
        email   = graphene.List(graphene.String)
        phone   = graphene.List(graphene.String)
        address = graphene.String()

    shop = graphene.Field(ShopType)

    def mutate(self, info, id, name=None, email=None, phone=None, address=None):
        s = Shop.objects.get(pk=id)
        if name:    s.name    = name
        if email:   s.email   = ",".join(email)
        if phone:   s.phone   = ",".join(phone)
        if address: s.address = address
        s.save()
        return UpdateShop(shop=s)

class DeleteShop(graphene.Mutation):
    class Arguments:
        id = graphene.Int(required=True)

    success = graphene.Boolean()

    def mutate(self, info, id):
        Shop.objects.get(pk=id).delete()
        return DeleteShop(success=True)

class Mutation(graphene.ObjectType):
    create_shop = CreateShop.Field()
    update_shop = UpdateShop.Field()
    delete_shop = DeleteShop.Field()

schema = graphene.Schema(query=Query, mutation=Mutation)