# # backend/app/models.py
# from sqlalchemy import Column, Integer, String, DateTime, Text, ForeignKey, Boolean, LargeBinary
# from sqlalchemy.orm import relationship
# from sqlalchemy.sql import func
# from .db import Base

# class Contract(Base):
#     __tablename__ = "contracts"
    
#     id = Column(Integer, primary_key=True, index=True)
#     title = Column(String(255), nullable=False)
#     description = Column(Text, nullable=True)
#     template_type = Column(String(100), nullable=False)  # "sale", "service", "nda", etc.
    
#     # Contract content
#     content = Column(Text, nullable=False)  # Original template content
#     filled_content = Column(Text, nullable=True)  # Content with filled data
    
#     # Metadata
#     created_at = Column(DateTime(timezone=True), server_default=func.now())
#     updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
#     # Status
#     is_completed = Column(Boolean, default=False)
#     is_signed = Column(Boolean, default=False)
    
#     # File info
#     original_file_hash = Column(String(64), nullable=True)
#     signed_file_path = Column(String(500), nullable=True)
    
#     # Relationships
#     signatures = relationship("Signature", back_populates="contract")
#     contract_data = relationship("ContractData", back_populates="contract", uselist=False)

# class ContractData(Base):
#     __tablename__ = "contract_data"
    
#     id = Column(Integer, primary_key=True, index=True)
#     contract_id = Column(Integer, ForeignKey("contracts.id"), nullable=False)
    
#     # Party A (Client)
#     party_a_name = Column(String(255), nullable=False)
#     party_a_address = Column(Text, nullable=True)
#     party_a_representative = Column(String(255), nullable=True)
#     party_a_phone = Column(String(50), nullable=True)
#     party_a_email = Column(String(255), nullable=True)
    
#     # Party B (Contractor)
#     party_b_name = Column(String(255), nullable=False)
#     party_b_address = Column(Text, nullable=True)
#     party_b_representative = Column(String(255), nullable=True)
#     party_b_phone = Column(String(50), nullable=True)
#     party_b_email = Column(String(255), nullable=True)
    
#     # Contract details
#     contract_value = Column(String(100), nullable=True)
#     start_date = Column(String(50), nullable=True)
#     end_date = Column(String(50), nullable=True)
#     payment_terms = Column(Text, nullable=True)
#     scope_of_work = Column(Text, nullable=True)
    
#     # Additional fields (JSON-like storage in text)
#     additional_fields = Column(Text, nullable=True)  # JSON string for flexible fields
    
#     # Relationships
#     contract = relationship("Contract", back_populates="contract_data")

# class Signature(Base):
#     __tablename__ = "signatures"
    
#     id = Column(Integer, primary_key=True, index=True)
#     contract_id = Column(Integer, ForeignKey("contracts.id"), nullable=False)
    
#     # Signer information
#     signer_name = Column(String(255), nullable=False)
#     signer_role = Column(String(100), nullable=False)  # "party_a", "party_b", "witness"
#     organization = Column(String(255), nullable=True)
#     email = Column(String(255), nullable=True)
    
#     # Cryptographic data
#     algorithm = Column(String(50), nullable=False)  # "RSA-PSS" or "ECDSA"
#     signature_value = Column(Text, nullable=False)  # Base64 encoded signature
#     public_key_pem = Column(Text, nullable=False)
#     private_key_encrypted = Column(LargeBinary, nullable=True)  # Encrypted private key for storage
    
#     # Hash and verification
#     content_hash = Column(String(64), nullable=False)  # SHA256 of signed content
#     is_verified = Column(Boolean, default=True)
#     verification_error = Column(Text, nullable=True)
    
#     # Timestamps
#     signed_at = Column(DateTime(timezone=True), server_default=func.now())
#     verified_at = Column(DateTime(timezone=True), nullable=True)
    
#     # Relationships
#     contract = relationship("Contract", back_populates="signatures")

# # Create tables
# def create_tables():
#     from .db import engine
#     Base.metadata.create_all(bind=engine)

from sqlalchemy import Column, String, Integer, Text, ForeignKey, func
from sqlalchemy.dialects.postgresql import TIMESTAMP
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()

class Contract(Base):
    __tablename__ = "contracts"
    id = Column(String, primary_key=True)
    file_name = Column(String, nullable=False)
    file_path = Column(Text, nullable=False)
    description = Column(Text)
    created_at = Column(TIMESTAMP(timezone=True), server_default=func.now())

class Signature(Base):
    __tablename__ = "signatures"
    id = Column(Integer, primary_key=True, autoincrement=True)
    contract_id = Column(String, ForeignKey("contracts.id", ondelete="CASCADE"))
    signer_name = Column(String)
    organization = Column(String)
    signature_type = Column(String)
    file_hash = Column(String)
    signature = Column(Text)
    public_key = Column(Text)
    created_at = Column(TIMESTAMP(timezone=True), server_default=func.now())
