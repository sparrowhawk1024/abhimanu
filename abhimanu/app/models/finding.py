from sqlalchemy import Column, Integer, String, JSON, DateTime
from sqlalchemy.sql import func
from app.database import Base

class ScanResult(Base):
    __tablename__ = "scan_results"

    id = Column(Integer, primary_key=True, index=True)
    target_url = Column(String)
    status = Column(String)  # e.g., "Running", "Completed", "Failed"
    found_links = Column(JSON, default=[])
    open_ports = Column(JSON, default=[])
    ai_brief = Column(String, nullable=True)
    categorized_intel = Column(JSON, default={}) # Stores Secrets & RBAC flaws
    created_at = Column(DateTime(timezone=True), server_default=func.now())