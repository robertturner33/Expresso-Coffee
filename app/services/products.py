from ..repositories.products import products_repository
from ..schemas.products import ProductCreateSchema, ProductItemReadSchema, ProductReadSchema, ProductItemCreateSchema


class ProductService:

    async def create(self, payload: ProductCreateSchema) -> ProductReadSchema:
        product = await products_repository.create(**payload.model_dump())
        return ProductReadSchema.model_validate(product)

    @classmethod
    def normalize_items(cls, product_list: list[ProductItemCreateSchema], products:list[ProductReadSchema]) -> list[ProductItemReadSchema]:
        _product_list: list[ProductItemReadSchema] = []

        if len(cart_product_list := product_list):
            for product_item in cart_product_list:
                product = next(
                    p for p in products if p.id == product_item.product_id
                )
                _product_list.append(
                    ProductItemReadSchema.model_validate(
                        {**product.__dict__, "quantity": product_item.quantity}
                    )
                )
        return _product_list
    
products_service = ProductService()
