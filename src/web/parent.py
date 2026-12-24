from fastapi import APIRouter, HTTPException, status

from services.parent import Parent as cls
from model.parent import Parent as parent_model


router = APIRouter(prefix='/v1/parents')


@router.get('/',status_code=status.HTTP_200_OK,name='Retrieve all parents',tags=['Parent'])
def getAllParentsAsync():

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
    name='Create a new parent',
    tags=['Parent']
)
def createParentAsync(parentInfo: parent_model):

    result = cls().createAsync(dict(parentInfo))

    if not result:
        raise HTTPException(
            status.HTTP_500_INTERNAL_SERVER_ERROR,
            "An internal server error occurred"
        )

    return {
        "details": "The parent has been created successfully"
    }


@router.put(
    '/update',
    status_code=status.HTTP_200_OK,
    name='Update an existing parent',
    tags=['Parent']
)
def updateParentAsync(id: int, parentInfo: parent_model):

    if id <= 0:
        raise HTTPException(
            status.HTTP_400_BAD_REQUEST,
            f"The parent ID {id} is invalid"
        )

    result = cls().updateAsync(id, dict(parentInfo))

    if not result:
        raise HTTPException(
            status.HTTP_500_INTERNAL_SERVER_ERROR,
            "An internal server error occurred"
        )

    return {
        "details": "The parent has been updated successfully"
    }


@router.get(
    '/find',
    status_code=status.HTTP_200_OK,
    name='Find an existing parent',
    summary='Find Parent',
    tags=['Parent']
)
def findParentAsync(id: int):

    if id <= 0:
        raise HTTPException(
            status.HTTP_400_BAD_REQUEST,
            f"The parent ID {id} is invalid"
        )

    result = cls().findAsync(id)

    if result is None:
        raise HTTPException(
            status.HTTP_404_NOT_FOUND,
            f"No parent was found with ID {id}"
        )

    return result


@router.delete(
    '/remove',
    status_code=status.HTTP_200_OK,
    name='Delete an existing parent',
    tags=['Parent']
)
def deleteParentAsync(id: int):

    if id <= 0:
        raise HTTPException(
            status.HTTP_400_BAD_REQUEST,
            f"The parent ID {id} is invalid"
        )

    result = cls().deleteAsync(id)

    if not result:
        raise HTTPException(
            status.HTTP_500_INTERNAL_SERVER_ERROR,
            "An internal server error occurred"
        )

    return {
        "details": "The parent has been deleted successfully"
    }
