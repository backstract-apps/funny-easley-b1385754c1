from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Profiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    full_name: Optional[str]=None
    mobile_number: Optional[str]=None
    kyc_status: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadProfiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    full_name: Optional[str]=None
    mobile_number: Optional[str]=None
    kyc_status: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class FixedDeposits(BaseModel):
    profile_id: Optional[Union[int, float]]=None
    amount: Optional[float]=None
    interest_rate: Optional[float]=None
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadFixedDeposits(BaseModel):
    profile_id: Optional[Union[int, float]]=None
    amount: Optional[float]=None
    interest_rate: Optional[float]=None
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class CreditCards(BaseModel):
    profile_id: Optional[Union[int, float]]=None
    fd_id: Optional[Union[int, float]]=None
    credit_limit: Optional[float]=None
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadCreditCards(BaseModel):
    profile_id: Optional[Union[int, float]]=None
    fd_id: Optional[Union[int, float]]=None
    credit_limit: Optional[float]=None
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Transactions(BaseModel):
    card_id: Optional[Union[int, float]]=None
    amount: Optional[float]=None
    merchant_name: Optional[str]=None
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadTransactions(BaseModel):
    card_id: Optional[Union[int, float]]=None
    amount: Optional[float]=None
    merchant_name: Optional[str]=None
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostProfiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    full_name: Optional[str]=None
    mobile_number: Optional[str]=None
    kyc_status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutProfilesId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    full_name: Optional[str]=None
    mobile_number: Optional[str]=None
    kyc_status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostCreditCards(BaseModel):
    profile_id: Optional[Union[int, float]]=None
    fd_id: Optional[Union[int, float]]=None
    credit_limit: Optional[Any]=None
    status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutCreditCardsId(BaseModel):
    id: Union[int, float] = Field(...)
    profile_id: Optional[Union[int, float]]=None
    fd_id: Optional[Union[int, float]]=None
    credit_limit: Optional[Any]=None
    status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostTransactions(BaseModel):
    card_id: Optional[Union[int, float]]=None
    amount: Optional[Any]=None
    merchant_name: Optional[str]=None
    status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutTransactionsId(BaseModel):
    id: Union[int, float] = Field(...)
    card_id: Optional[Union[int, float]]=None
    amount: Optional[Any]=None
    merchant_name: Optional[str]=None
    status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostFixedDeposits(BaseModel):
    profile_id: Optional[Union[int, float]]=None
    amount: Optional[Any]=None
    interest_rate: Optional[Any]=None
    status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutFixedDepositsId(BaseModel):
    id: Union[int, float] = Field(...)
    profile_id: Optional[Union[int, float]]=None
    amount: Optional[Any]=None
    interest_rate: Optional[Any]=None
    status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Union[int, float] = Field(...)
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetProfilesIdQueryParams(BaseModel):
    """Query parameter validation for get_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProfilesIdQueryParams(BaseModel):
    """Query parameter validation for delete_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetCreditCardsIdQueryParams(BaseModel):
    """Query parameter validation for get_credit_cards_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteCreditCardsIdQueryParams(BaseModel):
    """Query parameter validation for delete_credit_cards_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetTransactionsIdQueryParams(BaseModel):
    """Query parameter validation for get_transactions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTransactionsIdQueryParams(BaseModel):
    """Query parameter validation for delete_transactions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetFixedDepositsIdQueryParams(BaseModel):
    """Query parameter validation for get_fixed_deposits_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteFixedDepositsIdQueryParams(BaseModel):
    """Query parameter validation for delete_fixed_deposits_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
