
from fastapi import APIRouter, Depends, status

from expense_tracker.dependencies.tag import get_tag_controller
from expense_tracker.dependencies.auth import get_current_user
from expense_tracker.controllers.tag import TagController
from expense_tracker.schemas.tag import (
    TagCreate,
    TagResponse,
    TagUpdate
)


router = APIRouter(
    prefix="/tags",
    tags=["Tags"]
)


# CREATE TAG
@router.post(
    "/",
    response_model=TagResponse,
    status_code=status.HTTP_201_CREATED
)
async def create_tag(
    tag_data: TagCreate,
    controller: TagController = Depends(get_tag_controller),
    current_user=Depends(get_current_user)
):
    return await controller.create_tag(
        tag_data,
        current_user
    )


# GET ALL TAGS
@router.get(
    "/",
    response_model=list[TagResponse]
)
async def get_all_tags(
    skip: int = 0,
    limit: int = 10,
    controller: TagController = Depends(get_tag_controller),
    current_user=Depends(get_current_user)
):
    return await controller.get_all_tags(
        current_user,
        skip,
        limit
    )


# GET TAG BY ID
@router.get(
    "/{tag_id}",
    response_model=TagResponse
)
async def get_tag_by_id(
    tag_id: int,
    controller: TagController = Depends(get_tag_controller),
    current_user=Depends(get_current_user)
):
    return await controller.get_tag_by_id(
        tag_id,
        current_user
    )


# UPDATE TAG
@router.put(
    "/{tag_id}",
    response_model=TagResponse
)
async def update_tag(
    tag_id: int,
    tag_data: TagUpdate,
    controller: TagController = Depends(get_tag_controller),
    current_user=Depends(get_current_user)
):
    return await controller.update_tag(
        tag_id,
        tag_data,
        current_user
    )


# DELETE TAG
@router.delete("/{tag_id}")
async def delete_tag(
    tag_id: int,
    controller: TagController = Depends(get_tag_controller),
    current_user=Depends(get_current_user)
):
    return await controller.delete_tag(
        tag_id,
        current_user
    )