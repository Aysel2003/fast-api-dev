from fastapi import FastAPI, Response, status, HTTPException, Depends, APIRouter
from sqlalchemy.orm import Session
from typing import List, Optional
from .. import models, schemas, oauth2
from ..database import get_db
from sqlalchemy import func

router = APIRouter(
    prefix = "/posts",  ## just for simplicity
    tags = ["Posts"] ## in this case readibility increase in the fastapi documentation like it seperate posts and users
)

#@router.get('/', response_model = List[schemas.Post])
@router.get('/', response_model = List[schemas.PostOut]) ## so this is for response of joining posts
async def get_posts(db: Session = Depends(get_db), current_user: int = Depends(oauth2.get_current_user), 
                    Limit: int = 10, skip: int = 0, search: Optional[str] = ""): ## demeli bu o demekdir ki uje query parameterdir, yeni ne qeder post isteyirik o qeder gosterecek
                    ## default olaraq da 10 vermisik, indi postmana getsek patha ? qoyub limit = nece istediyimizi yaziceyik
    # cursor.execute("""SELECT * FROM posts""") ## so here, we just write the appropriate sql command
    # posts = cursor.fetchall() ## here i just want to retrieve all posts, if one post then fetchone
    ## so this is written when we want to get only our posts not see others posts:
    ########posts = db.query(models.Post).filter(models.Post.owner_id == current_user.id).all()
    ## but we dont need this feature right now that is why:
    #posts = db.query(models.Post).all() ## normalda bele olur
    #print(Limit)
    posts = db.query(models.Post).filter(models.Post.title.contains(search)).limit(Limit).offset(skip).all() ## ama biz query parameter isledirik ve limitli sayda post cixmagini isteyirik
    
    results = db.query(models.Post, func.count(models.Vote.post_id).label("votes")).join(
        models.Vote, models.Vote.post_id == models.Post.id, isouter = True).group_by(models.Post.id).filter(
            models.Post.title.contains(search)).limit(Limit).offset(skip).all() # so this is for joining two tables together
    ## print(results) select posts.*, Count(votes.post_id) as votes from posts left join votes on posts.id = votes.post_id group by posts.id
    
    
    return results ## so since connecting to real database, no need to retrieve data from my_post dictionary

@router.post('/', status_code = status.HTTP_201_CREATED, response_model = schemas.Post)
async def create_post(post: schemas.PostCreate, db: Session = Depends(get_db), current_user: int = Depends(oauth2.get_current_user)): ## so here it checks the class, and make sure that title and content are porvided with str
    # cursor.execute("""INSERT INTO posts (title, content, published) VALUES (%s, %s, %s) RETURNING * """,
    #                (post.title, post.content, post.published))
    # new_post = cursor.fetchone()
    # conn.commit() ## it is for saving the new row or entry to the pstgresql in pgadmin as well
    #new_post = models.Post(title = post.title, content = post.content, published = post.published) ## bes eger coxlu entry olsa neyniceysen durub hamsini elle daxil ediceysen
    new_post = models.Post(owner_id = current_user.id, **post.dict())
    db.add(new_post)
    db.commit()
    db.refresh(new_post)
    return new_post


@router.get("/{id}", response_model = schemas.PostOut) ## burda da postdan postouta ceviririk
async def get_post(id: int, db: Session = Depends(get_db), current_user: int = Depends(oauth2.get_current_user)):
    # cursor.execute("""Select * from posts where id = %s""", (str(id)))
    # post = cursor.fetchone()
    # post = db.query(models.Post).filter(models.Post.id == id).first() ## all da yaza bilerdim, ama men bilirem ki 1 id-e uygun 1 post var, vaxt itkisi olmasin
    
    post = db.query(models.Post, func.count(models.Vote.post_id).label("votes")).join( ## yene votelarin sayini da versin deye join eledik
        models.Vote, models.Vote.post_id == models.Post.id, isouter = True).group_by(models.Post.id).filter(models.Post.id == id).first()
    if not post:
        raise HTTPException(status_code = status.HTTP_404_NOT_FOUND,
                            detail = f'post with {id} was not found')
    if post.Post.owner_id != current_user.id:
        raise HTTPException(status_code = status.HTTP_403_FORBIDDEN, 
                            detail = "Not authorized to perform requested action")
    return post


@router.delete("/{id}", status_code = status.HTTP_204_NO_CONTENT)
async def delete_post(id: int, db: Session = Depends(get_db), current_user: int = Depends(oauth2.get_current_user)):
    # cursor.execute("""Delete from posts where id = %s returning *""", (str(id)))
    # deleted_post = cursor.fetchone()
    # conn.commit()
    post_query = db.query(models.Post).filter(models.Post.id == id)
    post = post_query.first()
    if post == None:
        raise HTTPException(status_code = status.HTTP_404_NOT_FOUND,
                            detail = f'post with {id} was not found')
    if post.owner_id != current_user.id:
        raise HTTPException(status_code = status.HTTP_403_FORBIDDEN, 
                            detail = "Not authorized to perform requested action")
    post_query.delete(synchronize_session  = False)
    db.commit()
    #return {'message': 'post was successfully deleted'}, if there is 204 status code
    #it will show nothing(like no content), and we need to return response
    return Response(status_code = status.HTTP_204_NO_CONTENT)


@router.put("/{id}", response_model = schemas.Post)
async def update_post(id: int, updated_post:schemas.PostCreate, db: Session = Depends(get_db), current_user: int = Depends(oauth2.get_current_user)):
    # cursor.execute("""Update posts set title = %s, content = %s, published = %s where id = %s returning *""", 
    #                (post.title, post.content, post.published, str(id)))
    # updated_post = cursor.fetchone()
    # conn.commit()
    post_query = db.query(models.Post).filter(models.Post.id == id)
    post = post_query.first()

    if post == None:
        raise HTTPException(status_code = status.HTTP_404_NOT_FOUND,
                            detail = f'post with {id} was not found')
    
    if post.owner_id != current_user.id:
        raise HTTPException(status_code = status.HTTP_403_FORBIDDEN, 
                            detail = "Not authorized to perform requested action")
    #post_query.update({'title': 'hey this is my updated title', 'content': 'hey this is my updated content'}, synchronize_session = False)
    post_query.update(updated_post.dict(), synchronize_session = False)
    db.commit()

    '''
    print(post) # demeli burda gedir postu tapir ama bizim postmanda yazdigimiz sekilde
    # yeni mypostdan yox, classda verilen sertlere gore postmanda yazdigimiz kimi update edir
    # ve bize gosterir
    post_dict = post.dict()
    post_dict['id'] = id # burda da axi normalda classda id yoxdu, id olmasi ucun be my postsa
    # add elemek ucun bunu yaziriq
    my_posts[index] = post_dict ## sonradan obsi postlari gostermesi ucun add edirik'''
    return post_query.first()