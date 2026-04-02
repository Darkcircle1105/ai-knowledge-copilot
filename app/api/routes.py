from fastapi import APIRouter, UploadFile, File
from app.models.schemas import (
    DocumentInput,
    QuestionInput,
    AnswerOutput,
    FileUploadResponse,
    RetrievedChunk,
)
from app.rag.retriever import RetrieverService
from app.rag.generator import LLMGenerator
from app.rag.file_loader import load_file_content
import os

router = APIRouter()
retriever_service = RetrieverService()
llm_generator = LLMGenerator()


@router.post("/upload")
def upload_document(doc: DocumentInput):
    chunks = retriever_service.index_document(doc.text, source="manual_input")
    return {
        "message": "Document indexed successfully",
        "chunks_count": len(chunks),
        "chunks": chunks,
    }


@router.post("/upload_file", response_model=FileUploadResponse)
async def upload_file(file: UploadFile = File(...)):
    os.makedirs("data", exist_ok=True)

    file_path = os.path.join("data", file.filename)

    with open(file_path, "wb") as f:
        content = await file.read()
        f.write(content)

    text = load_file_content(file_path)
    chunks = retriever_service.index_document(text, source=file.filename)

    return FileUploadResponse(
        filename=file.filename,
        chunks_count=len(chunks),
        message="File indexed successfully",
    )


@router.post("/ask", response_model=AnswerOutput)
def ask_question(question_input: QuestionInput):
    retrieved_chunks_raw = retriever_service.retrieve(question_input.question)

    answer = llm_generator.generate_answer(
        question=question_input.question,
        context_chunks=retrieved_chunks_raw,
    )

    retrieved_chunks = [
        RetrievedChunk(
            text=chunk["text"],
            source=chunk["source"],
            chunk_id=chunk["chunk_id"],
        )
        for chunk in retrieved_chunks_raw
    ]

    return AnswerOutput(
        question=question_input.question,
        retrieved_chunks=retrieved_chunks,
        answer=answer,
    )