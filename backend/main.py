from fastapi import Depends,FastAPI
from fastapi.middleware.cors import CORSMiddleware
from backend.models import Product
from backend.database import session,engine
import backend.database_models as database_models
from sqlalchemy.orm import Session

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000","http://3.80.83.210:3000"],
    allow_credentials=True,
    allow_headers=["*"],
    allow_methods = ["*"]
)

database_models.Base.metadata.create_all(bind=engine)

    
@app.get("/")
def greet():
    return "Hello, World!"

products = [
    Product(id=1,name="phone",description = "budget phone",price=99,quantity=10),
    Product(id=2,name="laptop",description="gaming laptop",price=999,quantity=6)
]

def get_db():
    db = session()
    try:
        yield db
    finally:
        db.close()

def init_db():
    db = session()
    
    count = db.query(database_models.Product).count()
    
    if count ==0:
        for pro in products:
            db.add(database_models.Product(**pro.model_dump()))
        db.commit()
        


@app.on_event("startup")
def startup():
    database_models.Base.metadata.create_all(bind=engine)
    init_db()

@app.get("/products")
def get_all_prods(db: Session = Depends(get_db)):
    db_products = db.query(database_models.Product).all()
    return db_products

@app.get("/product/{id}")
def get_pro_by_id(id: int,db: Session = Depends(get_db)):
    
    db_prod = db.query(database_models.Product).filter(database_models.Product.id == id).first()
    if db_prod:
        return db_prod
    return "product not found"


@app.post("/products")
def  add_product(product: Product,db: Session = Depends(get_db)):
    db.add(database_models.Product(**product.model_dump()))
    db.commit()
    return product

@app.put("/products/{id}")
def update_pro(id: int,product: Product,db: Session = Depends(get_db)):
    db_prod = db.query(database_models.Product).filter(database_models.Product.id == id).first()
    if db_prod:
        db_prod.name = product.name
        db_prod.description = product.description
        db_prod.price = product.price
        db_prod.quantity = product.quantity 
        db.commit()
        return "Product updated"
    else:
        return "Product not found"

@app.delete("/products/{id}")
def delete_prod(id: int,db: Session = Depends(get_db)):
    
    db_prod = db.query(database_models.Product).filter(database_models.Product.id == id).first()
    if db_prod:
        db.delete(db_prod)
        db.commit()
    else:
        return "Product not found"