from sqlalchemy import insert
from sqlalchemy.orm import Session
from app.product.model import Product

class ProductRepository:
    def __init__(self, session: Session) -> None:
        self.session = session

    
    def create_product(self, data) -> Product:
        """Insert and return created row."""
        stmt = insert(Product).values(**data).returning(Product)
        with self.session() as session:
            result  = session.execute(stmt)
            session.commit()
            return result.scalar_one()
        
products_repository = ProductRepository()
