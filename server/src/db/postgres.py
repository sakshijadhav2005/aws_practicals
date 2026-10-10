import datetime
from typing import AsyncGenerator
from sqlalchemy import Column, String, Text, DateTime, JSON, ForeignKey, Float
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
from sqlalchemy.orm import declarative_base, relationship
from src.config import settings

Base = declarative_base()

class ResearchSession(Base):
    __tablename__ = "research_sessions"
    
    id = Column(String(36), primary_key=True)
    disease = Column(String(255), nullable=False, index=True)
    research_goal = Column(Text, nullable=False)
    status = Column(String(50), default="INITIATED")  # INITIATED, RUNNING, COMPLETED, FAILED
    created_at = Column(DateTime, default=datetime.datetime.utcnow)
    completed_at = Column(DateTime, nullable=True)
    metadata_payload = Column(JSON, nullable=True)
    
    reports = relationship("ResearchReport", back_populates="session", cascade="all, delete-orphan")
    evidence_items = relationship("EvidenceRecord", back_populates="session", cascade="all, delete-orphan")

class ResearchReport(Base):
    __tablename__ = "research_reports"
    
    id = Column(String(36), primary_key=True)
    session_id = Column(String(36), ForeignKey("research_sessions.id"), nullable=False)
    executive_summary = Column(Text, nullable=False)
    key_findings = Column(JSON, nullable=False)
    evidence_table = Column(JSON, nullable=False)
    clinical_trial_summary = Column(JSON, nullable=False)
    safety_summary = Column(JSON, nullable=False)
    research_gaps = Column(JSON, nullable=False)
    citations = Column(JSON, nullable=False)
    confidence_score = Column(Float, default=0.0)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)
    
    session = relationship("ResearchSession", back_populates="reports")

class EvidenceRecord(Base):
    __tablename__ = "evidence_records"
    
    id = Column(String(36), primary_key=True)
    session_id = Column(String(36), ForeignKey("research_sessions.id"), nullable=False)
    source_type = Column(String(50), nullable=False)  # PUBMED, CLINICAL_TRIAL, BIOMARKER, SAFETY
    source_id = Column(String(100), nullable=False)   # PMID, NCT_ID, UniProt ID
    title = Column(String(500), nullable=False)
    extracted_claim = Column(Text, nullable=False)
    confidence = Column(Float, default=1.0)
    meta = Column(JSON, nullable=True)
    
    session = relationship("ResearchSession", back_populates="evidence_items")

# Async Engine & SessionMaker
engine = create_async_engine(settings.DATABASE_URL, echo=False, future=True)
AsyncSessionLocal = async_sessionmaker(engine, expire_on_commit=False, class_=AsyncSession)

async def init_db():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

async def get_db() -> AsyncGenerator[AsyncSession, None]:
    async with AsyncSessionLocal() as session:
        try:
            yield session
        finally:
            await session.close()
