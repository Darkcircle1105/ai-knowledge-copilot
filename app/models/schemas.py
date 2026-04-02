from pydantic import BaseModel


class DocumentInput(BaseModel):
    text: str


class QuestionInput(BaseModel):
    question: str


class RetrievedChunk(BaseModel):
    text: str
    source: str
    chunk_id: int


class AnswerOutput(BaseModel):
    question: str
    retrieved_chunks: list[RetrievedChunk]
    answer: str


class FileUploadResponse(BaseModel):
    filename: str
    chunks_count: int
    message: str