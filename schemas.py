from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Customers(BaseModel):
    name: Optional[str]=None
    contact_details: Optional[str]=None
    responsible_employee_id: Optional[int]=None


class ReadCustomers(BaseModel):
    name: Optional[str]=None
    contact_details: Optional[str]=None
    responsible_employee_id: Optional[int]=None
    class Config:
        from_attributes = True


class Interactions(BaseModel):
    customer_id: Optional[int]=None
    employee_id: Optional[int]=None
    type: Optional[str]=None
    details: Optional[str]=None


class ReadInteractions(BaseModel):
    customer_id: Optional[int]=None
    employee_id: Optional[int]=None
    type: Optional[str]=None
    details: Optional[str]=None
    class Config:
        from_attributes = True


class Employees(BaseModel):
    name: Optional[str]=None
    contact_details: Optional[str]=None


class ReadEmployees(BaseModel):
    name: Optional[str]=None
    contact_details: Optional[str]=None
    class Config:
        from_attributes = True




class PostCustomers(BaseModel):
    name: Optional[str]=None
    contact_details: Optional[str]=None
    responsible_employee_id: Optional[int]=None

    class Config:
        from_attributes = True



class PutEmployeesEmployeeId(BaseModel):
    employee_id: Optional[int]=None
    name: Optional[str]=None
    contact_details: Optional[str]=None

    class Config:
        from_attributes = True



class PutCustomersCustomerId(BaseModel):
    customer_id: Optional[int]=None
    name: Optional[str]=None
    contact_details: Optional[str]=None
    responsible_employee_id: Optional[int]=None

    class Config:
        from_attributes = True



class PostInteractions(BaseModel):
    customer_id: Optional[int]=None
    employee_id: Optional[int]=None
    type: Optional[str]=None
    details: Optional[str]=None

    class Config:
        from_attributes = True



class PutInteractionsInteractionId(BaseModel):
    interaction_id: Optional[int]=None
    customer_id: Optional[int]=None
    employee_id: Optional[int]=None
    type: Optional[str]=None
    details: Optional[str]=None

    class Config:
        from_attributes = True



class PostEmployees(BaseModel):
    name: Optional[str]=None
    contact_details: Optional[str]=None

    class Config:
        from_attributes = True

