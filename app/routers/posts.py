from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from .. import models, schema, oath
from ..database import get_db
from ..oath import outh2_scheme
router = APIRouter(
    prefix="/posts",
    tags=["Posts"]
)

@router.get('/',response_model=List[schema.PostGet],)
def get_posts(db: Session = Depends(get_db), curr_user: int = Depends(oath.get_current_user)):
    posts = db.query(models.Posts).filter(models.Posts.user_id == curr_user.id).order_by(models.Posts.created_at.desc()).all()
    return posts

@router.post('/', status_code=status.HTTP_201_CREATED)
def create_post(request: schema.Post, db: Session = Depends(get_db), curr_user: int = Depends(oath.get_current_user)):
    print(curr_user.email)
    new_post = models.Posts(**request.dict(),user_id= curr_user.id)
    db.add(new_post)
    db.commit()
    db.refresh(new_post)
    return new_post

@router.get('/{id}')
def get_post(id: int, db: Session = Depends(get_db), curr_user: int = Depends(oath.get_current_user)):
    new_post = db.query(models.Posts).filter(models.Posts.id == id).first()
    if not new_post:
        raise  HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Post with {id} not found")
    
    return new_post

@router.delete('/{id}')
def get_post(id: int, db: Session = Depends(get_db), curr_user: int = Depends(oath.get_current_user)):
    # cur.execute("""DELETE FROM posts WHERE id = %s RETURNING *""", (id,))
    new_post = db.query(models.Posts).filter(models.Posts.id == id)

    if not new_post.first():
        raise  HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Post with {id} not found")

    new_post.delete(synchronize_session=False)
    db.commit()
    return {
        "data": f'the post with id {id} deleted' 
    }

@router.put('/{id}')
def get_post(id: int, request: schema.Post, db: Session = Depends(get_db), curr_user: int = Depends(oath.get_current_user)):
    # cur.execute("""UPDATE posts SET title=%s, content=%s, published=%s WHERE id = %s RETURNING *""", (request.title, request.content, request.published, id))
    # new_post = cur.fetchone()
    new_post = db.query(models.Posts).filter(models.Posts.id == id)
    if not new_post.first():
        raise  HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Post with {id} not found")
    new_post.update(request.dict(), synchronize_session=False)
    db.commit()
    return new_post.first()