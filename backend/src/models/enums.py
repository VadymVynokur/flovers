from enum import StrEnum


class UserRole(StrEnum):
    CUSTOMER = "customer"
    EMPLOYEE = "employee"


class OrderStatus(StrEnum):
    PENDING = "pending"
    IN_PROGRESS = "in_progress"
    READY = "ready"
    COMPLETED = "completed"
    CANCELLED = "cancelled"


class OrderItemStatus(StrEnum):
    PENDING = "pending"
    ASSEMBLING = "assembling"
    READY = "ready"
