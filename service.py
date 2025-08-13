from sqlalchemy.orm import Session, aliased
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


async def post_customers(db: Session, raw_data: schemas.PostCustomers):
    name: str = raw_data.name
    contact_details: str = raw_data.contact_details
    responsible_employee_id: int = raw_data.responsible_employee_id

    record_to_be_added = {
        "name": name,
        "contact_details": contact_details,
        "responsible_employee_id": responsible_employee_id,
    }
    new_customers = models.Customers(**record_to_be_added)
    db.add(new_customers)
    db.commit()
    db.refresh(new_customers)
    customers_inserted_record = new_customers.to_dict()

    res = {
        "customers_inserted_record": customers_inserted_record,
    }
    return res


async def put_employees_employee_id(
    db: Session, raw_data: schemas.PutEmployeesEmployeeId
):
    employee_id: int = raw_data.employee_id
    name: str = raw_data.name
    contact_details: str = raw_data.contact_details

    query = db.query(models.Employees)
    query = query.filter(and_(models.Employees.employee_id == employee_id))
    employees_edited_record = query.first()

    if employees_edited_record:
        for key, value in {
            "name": name,
            "employee_id": employee_id,
            "contact_details": contact_details,
        }.items():
            setattr(employees_edited_record, key, value)

        db.commit()
        db.refresh(employees_edited_record)

        employees_edited_record = (
            employees_edited_record.to_dict()
            if hasattr(employees_edited_record, "to_dict")
            else vars(employees_edited_record)
        )
    res = {
        "employees_edited_record": employees_edited_record,
    }
    return res


async def delete_employees_employee_id(db: Session, employee_id: int):

    query = db.query(models.Employees)
    query = query.filter(and_(models.Employees.employee_id == employee_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        employees_deleted = record_to_delete.to_dict()
    else:
        employees_deleted = record_to_delete
    res = {
        "employees_deleted": employees_deleted,
    }
    return res


async def put_customers_customer_id(
    db: Session, raw_data: schemas.PutCustomersCustomerId
):
    customer_id: int = raw_data.customer_id
    name: str = raw_data.name
    contact_details: str = raw_data.contact_details
    responsible_employee_id: int = raw_data.responsible_employee_id

    query = db.query(models.Customers)
    query = query.filter(and_(models.Customers.customer_id == customer_id))
    customers_edited_record = query.first()

    if customers_edited_record:
        for key, value in {
            "name": name,
            "customer_id": customer_id,
            "contact_details": contact_details,
            "responsible_employee_id": responsible_employee_id,
        }.items():
            setattr(customers_edited_record, key, value)

        db.commit()
        db.refresh(customers_edited_record)

        customers_edited_record = (
            customers_edited_record.to_dict()
            if hasattr(customers_edited_record, "to_dict")
            else vars(customers_edited_record)
        )
    res = {
        "customers_edited_record": customers_edited_record,
    }
    return res


async def delete_customers_customer_id(db: Session, customer_id: int):

    query = db.query(models.Customers)
    query = query.filter(and_(models.Customers.customer_id == customer_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        customers_deleted = record_to_delete.to_dict()
    else:
        customers_deleted = record_to_delete
    res = {
        "customers_deleted": customers_deleted,
    }
    return res


async def get_interactions(db: Session):

    query = db.query(models.Interactions)

    interactions_all = query.all()
    interactions_all = (
        [new_data.to_dict() for new_data in interactions_all]
        if interactions_all
        else interactions_all
    )
    res = {
        "interactions_all": interactions_all,
    }
    return res


async def get_interactions_interaction_id(db: Session, interaction_id: int):

    query = db.query(models.Interactions)
    query = query.filter(and_(models.Interactions.interaction_id == interaction_id))

    interactions_one = query.first()

    interactions_one = (
        (
            interactions_one.to_dict()
            if hasattr(interactions_one, "to_dict")
            else vars(interactions_one)
        )
        if interactions_one
        else interactions_one
    )

    res = {
        "interactions_one": interactions_one,
    }
    return res


async def post_interactions(db: Session, raw_data: schemas.PostInteractions):
    customer_id: int = raw_data.customer_id
    employee_id: int = raw_data.employee_id
    type: str = raw_data.type
    details: str = raw_data.details

    record_to_be_added = {
        "type": type,
        "details": details,
        "customer_id": customer_id,
        "employee_id": employee_id,
    }
    new_interactions = models.Interactions(**record_to_be_added)
    db.add(new_interactions)
    db.commit()
    db.refresh(new_interactions)
    interactions_inserted_record = new_interactions.to_dict()

    res = {
        "interactions_inserted_record": interactions_inserted_record,
    }
    return res


async def put_interactions_interaction_id(
    db: Session, raw_data: schemas.PutInteractionsInteractionId
):
    interaction_id: int = raw_data.interaction_id
    customer_id: int = raw_data.customer_id
    employee_id: int = raw_data.employee_id
    type: str = raw_data.type
    details: str = raw_data.details

    query = db.query(models.Interactions)
    query = query.filter(and_(models.Interactions.interaction_id == interaction_id))
    interactions_edited_record = query.first()

    if interactions_edited_record:
        for key, value in {
            "type": type,
            "details": details,
            "customer_id": customer_id,
            "employee_id": employee_id,
            "interaction_id": interaction_id,
        }.items():
            setattr(interactions_edited_record, key, value)

        db.commit()
        db.refresh(interactions_edited_record)

        interactions_edited_record = (
            interactions_edited_record.to_dict()
            if hasattr(interactions_edited_record, "to_dict")
            else vars(interactions_edited_record)
        )
    res = {
        "interactions_edited_record": interactions_edited_record,
    }
    return res


async def delete_interactions_interaction_id(db: Session, interaction_id: int):

    query = db.query(models.Interactions)
    query = query.filter(and_(models.Interactions.interaction_id == interaction_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        interactions_deleted = record_to_delete.to_dict()
    else:
        interactions_deleted = record_to_delete
    res = {
        "interactions_deleted": interactions_deleted,
    }
    return res


async def get_employees(db: Session):

    query = db.query(models.Employees)

    employees_all = query.all()
    employees_all = (
        [new_data.to_dict() for new_data in employees_all]
        if employees_all
        else employees_all
    )
    res = {
        "employees_all": employees_all,
    }
    return res


async def get_employees_employee_id(db: Session, employee_id: int):

    query = db.query(models.Employees)
    query = query.filter(and_(models.Employees.employee_id == employee_id))

    employees_one = query.first()

    employees_one = (
        (
            employees_one.to_dict()
            if hasattr(employees_one, "to_dict")
            else vars(employees_one)
        )
        if employees_one
        else employees_one
    )

    res = {
        "employees_one": employees_one,
    }
    return res


async def post_employees(db: Session, raw_data: schemas.PostEmployees):
    name: str = raw_data.name
    contact_details: str = raw_data.contact_details

    record_to_be_added = {"name": name, "contact_details": contact_details}
    new_employees = models.Employees(**record_to_be_added)
    db.add(new_employees)
    db.commit()
    db.refresh(new_employees)
    employees_inserted_record = new_employees.to_dict()

    res = {
        "employees_inserted_record": employees_inserted_record,
    }
    return res


async def get_customers_customer_id(db: Session, customer_id: int):

    query = db.query(models.Customers)
    query = query.filter(and_(models.Customers.customer_id == customer_id))

    customers_one = query.first()

    customers_one = (
        (
            customers_one.to_dict()
            if hasattr(customers_one, "to_dict")
            else vars(customers_one)
        )
        if customers_one
        else customers_one
    )

    res = {
        "customers_one": customers_one,
    }
    return res


async def get_customers(db: Session):

    query = db.query(models.Customers)

    customers_all = query.all()
    customers_all = (
        [new_data.to_dict() for new_data in customers_all]
        if customers_all
        else customers_all
    )
    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {},
    }
    return res
