from fastapi import APIRouter, HTTPException, status
from services.user import User as cls
from model.user import User as user_model


router = APIRouter(prefix='/v1/users')

@router.get(
    '/',
    status_code=status.HTTP_200_OK,
    name='Retrieve all users',
    tags=['User']
)
def getAllUsersAsync():

    result = cls().readAllAsync()

    if result is None:
        raise HTTPException(
            status.HTTP_500_INTERNAL_SERVER_ERROR,
            "An internal server error occurred"
        )

    return result


@router.post(
    '/create',
    status_code=status.HTTP_201_CREATED,
    name='Create a new user',
    tags=['User']
)
def createUserAsync(userInfo: user_model):

    result = cls().createAsync(dict(userInfo))

    if not result:
        raise HTTPException(
            status.HTTP_500_INTERNAL_SERVER_ERROR,
            "An internal server error occurred"
        )

    return {
        "details": "The user has been created successfully"
    }


@router.put(
    '/update',
    status_code=status.HTTP_200_OK,
    name='Update an existing user',
    tags=['User']
)
def updateUserAsync(id: int, userInfo: user_model):

    if id <= 0:
        raise HTTPException(
            status.HTTP_400_BAD_REQUEST,
            f"The user ID {id} is invalid"
        )

    result = cls().updateAsync(id, dict(userInfo))

    if not result:
        raise HTTPException(
            status.HTTP_500_INTERNAL_SERVER_ERROR,
            "An internal server error occurred"
        )

    return {
        "details": "The user has been updated successfully"
    }


@router.get(
    '/find',
    status_code=status.HTTP_200_OK,
    name='Find an existing user',
    summary='Find User',
    tags=['User']
)
def findUserAsync(id: int):

    if id <= 0:
        raise HTTPException(
            status.HTTP_400_BAD_REQUEST,
            f"The user ID {id} is invalid"
        )

    result = cls().findAsync(id)

    if result is None:
        raise HTTPException(
            status.HTTP_404_NOT_FOUND,
            f"No user was found with ID {id}"
        )

    return result


@router.delete(
    '/remove',
    status_code=status.HTTP_200_OK,
    name='Delete an existing user',
    tags=['User']
)
def deleteUserAsync(id: int):

    if id <= 0:
        raise HTTPException(
            status.HTTP_400_BAD_REQUEST,
            f"The user ID {id} is invalid"
        )

    result = cls().deleteAsync(id)

    if not result:
        raise HTTPException(
            status.HTTP_500_INTERNAL_SERVER_ERROR,
            "An internal server error occurred"
        )

    return {
        "details": "The user has been deleted successfully"
    }
