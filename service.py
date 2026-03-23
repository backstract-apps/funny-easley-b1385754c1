from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException, status
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    if not date_string.strip():
        return datetime.now()
    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                return datetime.now()
    else:
        # Try to determine format based on first segment
        parts = date_string.split("-")
        if len(parts[0]) == 4:
            # Likely YYYY-MM-DD format
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        # Try DD-MM-YYYY format
        try:
            return datetime.strptime(date_string, "%d-%m-%Y")
        except ValueError:
            return datetime.now()

        # Fallback: try YYYY-MM-DD if not already tried
        if len(parts[0]) != 4:
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        return datetime.now()


async def get_profiles(request: Request, db: Session):

    query = db.query(models.Profiles)

    profiles_all = query.all()
    profiles_all = (
        [new_data.to_dict() for new_data in profiles_all]
        if profiles_all
        else profiles_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profiles_all": profiles_all},
    }
    return res


async def get_profiles_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Profiles)
    query = query.filter(and_(models.Profiles.id == id))

    profiles_one = query.first()

    profiles_one = (
        (
            profiles_one.to_dict()
            if hasattr(profiles_one, "to_dict")
            else vars(profiles_one)
        )
        if profiles_one
        else profiles_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profiles_one": profiles_one},
    }
    return res


async def post_profiles(
    request: Request,
    db: Session,
    raw_data: schemas.PostProfiles,
):
    user_id: Union[int, float] = raw_data.user_id
    full_name: str = raw_data.full_name
    mobile_number: str = raw_data.mobile_number
    kyc_status: str = raw_data.kyc_status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "user_id": user_id,
        "full_name": full_name,
        "kyc_status": kyc_status,
        "created_at_dt": created_at_dt,
        "mobile_number": mobile_number,
    }
    new_profiles = models.Profiles(**record_to_be_added)
    db.add(new_profiles)
    db.commit()
    # db.refresh(new_profiles)
    profiles_inserted_record = new_profiles.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profiles_inserted_record": profiles_inserted_record},
    }
    return res


async def put_profiles_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutProfilesId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    full_name: str = raw_data.full_name
    mobile_number: str = raw_data.mobile_number
    kyc_status: str = raw_data.kyc_status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Profiles)
    query = query.filter(and_(models.Profiles.id == id))
    profiles_edited_record = query.first()

    if profiles_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "full_name": full_name,
            "kyc_status": kyc_status,
            "created_at_dt": created_at_dt,
            "mobile_number": mobile_number,
        }.items():
            setattr(profiles_edited_record, key, value)

        db.commit()

        # db.refresh(profiles_edited_record)

        profiles_edited_record = (
            profiles_edited_record.to_dict()
            if hasattr(profiles_edited_record, "to_dict")
            else vars(profiles_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profiles_edited_record": profiles_edited_record},
    }
    return res


async def delete_profiles_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Profiles)
    query = query.filter(and_(models.Profiles.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        profiles_deleted = record_to_delete.to_dict()
    else:
        profiles_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profiles_deleted": profiles_deleted},
    }
    return res


async def get_credit_cards(request: Request, db: Session):

    query = db.query(models.CreditCards)

    credit_cards_all = query.all()
    credit_cards_all = (
        [new_data.to_dict() for new_data in credit_cards_all]
        if credit_cards_all
        else credit_cards_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"credit_cards_all": credit_cards_all},
    }
    return res


async def get_credit_cards_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.CreditCards)
    query = query.filter(and_(models.CreditCards.id == id))

    credit_cards_one = query.first()

    credit_cards_one = (
        (
            credit_cards_one.to_dict()
            if hasattr(credit_cards_one, "to_dict")
            else vars(credit_cards_one)
        )
        if credit_cards_one
        else credit_cards_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"credit_cards_one": credit_cards_one},
    }
    return res


async def post_credit_cards(
    request: Request,
    db: Session,
    raw_data: schemas.PostCreditCards,
):
    profile_id: Union[int, float] = raw_data.profile_id
    fd_id: Union[int, float] = raw_data.fd_id
    credit_limit: float = raw_data.credit_limit
    status: str = raw_data.status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "fd_id": fd_id,
        "status": status,
        "profile_id": profile_id,
        "credit_limit": credit_limit,
        "created_at_dt": created_at_dt,
    }
    new_credit_cards = models.CreditCards(**record_to_be_added)
    db.add(new_credit_cards)
    db.commit()
    # db.refresh(new_credit_cards)
    credit_cards_inserted_record = new_credit_cards.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"credit_cards_inserted_record": credit_cards_inserted_record},
    }
    return res


async def put_credit_cards_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutCreditCardsId,
):
    id: Union[int, float] = raw_data.id
    profile_id: Union[int, float] = raw_data.profile_id
    fd_id: Union[int, float] = raw_data.fd_id
    credit_limit: float = raw_data.credit_limit
    status: str = raw_data.status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.CreditCards)
    query = query.filter(and_(models.CreditCards.id == id))
    credit_cards_edited_record = query.first()

    if credit_cards_edited_record:
        for key, value in {
            "id": id,
            "fd_id": fd_id,
            "status": status,
            "profile_id": profile_id,
            "credit_limit": credit_limit,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(credit_cards_edited_record, key, value)

        db.commit()

        # db.refresh(credit_cards_edited_record)

        credit_cards_edited_record = (
            credit_cards_edited_record.to_dict()
            if hasattr(credit_cards_edited_record, "to_dict")
            else vars(credit_cards_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"credit_cards_edited_record": credit_cards_edited_record},
    }
    return res


async def delete_credit_cards_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.CreditCards)
    query = query.filter(and_(models.CreditCards.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        credit_cards_deleted = record_to_delete.to_dict()
    else:
        credit_cards_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"credit_cards_deleted": credit_cards_deleted},
    }
    return res


async def get_transactions(request: Request, db: Session):

    query = db.query(models.Transactions)

    transactions_all = query.all()
    transactions_all = (
        [new_data.to_dict() for new_data in transactions_all]
        if transactions_all
        else transactions_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"transactions_all": transactions_all},
    }
    return res


async def get_transactions_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Transactions)
    query = query.filter(and_(models.Transactions.id == id))

    transactions_one = query.first()

    transactions_one = (
        (
            transactions_one.to_dict()
            if hasattr(transactions_one, "to_dict")
            else vars(transactions_one)
        )
        if transactions_one
        else transactions_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"transactions_one": transactions_one},
    }
    return res


async def post_transactions(
    request: Request,
    db: Session,
    raw_data: schemas.PostTransactions,
):
    card_id: Union[int, float] = raw_data.card_id
    amount: float = raw_data.amount
    merchant_name: str = raw_data.merchant_name
    status: str = raw_data.status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "amount": amount,
        "status": status,
        "card_id": card_id,
        "created_at_dt": created_at_dt,
        "merchant_name": merchant_name,
    }
    new_transactions = models.Transactions(**record_to_be_added)
    db.add(new_transactions)
    db.commit()
    # db.refresh(new_transactions)
    transactions_inserted_record = new_transactions.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"transactions_inserted_record": transactions_inserted_record},
    }
    return res


async def put_transactions_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutTransactionsId,
):
    id: Union[int, float] = raw_data.id
    card_id: Union[int, float] = raw_data.card_id
    amount: float = raw_data.amount
    merchant_name: str = raw_data.merchant_name
    status: str = raw_data.status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Transactions)
    query = query.filter(and_(models.Transactions.id == id))
    transactions_edited_record = query.first()

    if transactions_edited_record:
        for key, value in {
            "id": id,
            "amount": amount,
            "status": status,
            "card_id": card_id,
            "created_at_dt": created_at_dt,
            "merchant_name": merchant_name,
        }.items():
            setattr(transactions_edited_record, key, value)

        db.commit()

        # db.refresh(transactions_edited_record)

        transactions_edited_record = (
            transactions_edited_record.to_dict()
            if hasattr(transactions_edited_record, "to_dict")
            else vars(transactions_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"transactions_edited_record": transactions_edited_record},
    }
    return res


async def delete_transactions_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Transactions)
    query = query.filter(and_(models.Transactions.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        transactions_deleted = record_to_delete.to_dict()
    else:
        transactions_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"transactions_deleted": transactions_deleted},
    }
    return res


async def get_fixed_deposits(request: Request, db: Session):

    query = db.query(models.FixedDeposits)

    fixed_deposits_all = query.all()
    fixed_deposits_all = (
        [new_data.to_dict() for new_data in fixed_deposits_all]
        if fixed_deposits_all
        else fixed_deposits_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"fixed_deposits_all": fixed_deposits_all},
    }
    return res


async def get_fixed_deposits_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.FixedDeposits)
    query = query.filter(and_(models.FixedDeposits.id == id))

    fixed_deposits_one = query.first()

    fixed_deposits_one = (
        (
            fixed_deposits_one.to_dict()
            if hasattr(fixed_deposits_one, "to_dict")
            else vars(fixed_deposits_one)
        )
        if fixed_deposits_one
        else fixed_deposits_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"fixed_deposits_one": fixed_deposits_one},
    }
    return res


async def post_fixed_deposits(
    request: Request,
    db: Session,
    raw_data: schemas.PostFixedDeposits,
):
    profile_id: Union[int, float] = raw_data.profile_id
    amount: float = raw_data.amount
    interest_rate: float = raw_data.interest_rate
    status: str = raw_data.status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "amount": amount,
        "status": status,
        "profile_id": profile_id,
        "created_at_dt": created_at_dt,
        "interest_rate": interest_rate,
    }
    new_fixed_deposits = models.FixedDeposits(**record_to_be_added)
    db.add(new_fixed_deposits)
    db.commit()
    # db.refresh(new_fixed_deposits)
    fixed_deposits_inserted_record = new_fixed_deposits.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"fixed_deposits_inserted_record": fixed_deposits_inserted_record},
    }
    return res


async def put_fixed_deposits_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutFixedDepositsId,
):
    id: Union[int, float] = raw_data.id
    profile_id: Union[int, float] = raw_data.profile_id
    amount: float = raw_data.amount
    interest_rate: float = raw_data.interest_rate
    status: str = raw_data.status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.FixedDeposits)
    query = query.filter(and_(models.FixedDeposits.id == id))
    fixed_deposits_edited_record = query.first()

    if fixed_deposits_edited_record:
        for key, value in {
            "id": id,
            "amount": amount,
            "status": status,
            "profile_id": profile_id,
            "created_at_dt": created_at_dt,
            "interest_rate": interest_rate,
        }.items():
            setattr(fixed_deposits_edited_record, key, value)

        db.commit()

        # db.refresh(fixed_deposits_edited_record)

        fixed_deposits_edited_record = (
            fixed_deposits_edited_record.to_dict()
            if hasattr(fixed_deposits_edited_record, "to_dict")
            else vars(fixed_deposits_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"fixed_deposits_edited_record": fixed_deposits_edited_record},
    }
    return res


async def delete_fixed_deposits_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.FixedDeposits)
    query = query.filter(and_(models.FixedDeposits.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        fixed_deposits_deleted = record_to_delete.to_dict()
    else:
        fixed_deposits_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"fixed_deposits_deleted": fixed_deposits_deleted},
    }
    return res


async def get_users(request: Request, db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def get_users_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def post_users(
    request: Request,
    db: Session,
    raw_data: schemas.PostUsers,
):
    email: str = raw_data.email
    password: str = raw_data.password
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "email": email,
        "password": password,
        "created_at_dt": created_at_dt,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    # db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def put_users_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutUsersId,
):
    id: Union[int, float] = raw_data.id
    email: str = raw_data.email
    password: str = raw_data.password
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "password": password,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()

        # db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def delete_users_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res
