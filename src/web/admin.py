from fastapi import APIRouter, HTTPException, status

from services.admin import Admin as cls
from model.admin import Admin as admin_model


router = APIRouter(prefix='/v1/admins')


@router.get(
    '/',
    status_code=status.HTTP_200_OK,
    name='Retrieve all admins',
        tags=['Admin']
)
def getAllAdminsAsync():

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
    name='Create a new admin',
    tags=['Admin']
)
def createAdminAsync(adminInfo: admin_model):

    result = cls().createAsync(dict(adminInfo))

    if not result:
        raise HTTPException(
            status.HTTP_500_INTERNAL_SERVER_ERROR,
            "An internal server error occurred"
        )

    return {
        "details": "The admin has been created successfully"
    }


@router.put(
    '/update',
    status_code=status.HTTP_200_OK,
    name='Update an existing admin',
            tags=['Admin']
)
def updateAdminAsync(id: int, adminInfo: admin_model):

    if id <= 0:
        raise HTTPException(
            status.HTTP_400_BAD_REQUEST,
            f"The admin ID {id} is invalid"
        )

    result = cls().updateAsync(id, dict(adminInfo))

    if not result:
        raise HTTPException(
            status.HTTP_500_INTERNAL_SERVER_ERROR,
            "An internal server error occurred"
        )

    return {
        "details": "The admin has been updated successfully"
    }


@router.get(
    '/find',
    status_code=status.HTTP_200_OK,
    name='Find an existing admin',
    summary='Find Admin',
    tags=['Admin']
)
def findAdminAsync(id: int):

    if id <= 0:
        raise HTTPException(
            status.HTTP_400_BAD_REQUEST,
            f"The admin ID {id} is invalid"
        )

    result = cls().findAsync(id)

    if result is None:
        raise HTTPException(
            status.HTTP_404_NOT_FOUND,
            f"No admin was found with ID {id}"
        )

    return result


@router.delete(
    '/remove',
    status_code=status.HTTP_200_OK,
    name='Delete an existing admin',
            tags=['Admin']
)
def deleteAdminAsync(id: int):

    if id <= 0:
        raise HTTPException(
            status.HTTP_400_BAD_REQUEST,
            f"The admin ID {id} is invalid"
        )

    result = cls().deleteAsync(id)

    if not result:
        raise HTTPException(
            status.HTTP_500_INTERNAL_SERVER_ERROR,
            "An internal server error occurred"
        )

    return {
        "details": "The admin has been deleted successfully"
    }
