from sqlalchemy.orm import Session
from app import models, schemas

def create_product(db: Session, product: schemas.ProductCreate):
    db_product = models.Product(**product.dict())
    db.add(db_product)
    db.commit()
    db.refresh(db_product)
    return db_product

def get_products(db: Session):
    return db.query(models.Product).all()

def create_order(db: Session, order: schemas.OrderCreate):
    product = db.query(models.Product).filter(models.Product.id == order.product_id).first()
    total = product.price * order.quantity

    db_order = models.Order(
        product_id=order.product_id,
        quantity=order.quantity,
        total_price=total,
        customer_name=order.customer_name,
    )
    db.add(db_order)
    db.commit()
    db.refresh(db_order)
    return db_order
