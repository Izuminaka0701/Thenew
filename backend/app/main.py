import os, base64
from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from fastapi.responses import FileResponse
from pathlib import Path
from dotenv import load_dotenv
from .utils import gen_id, file_sha256_hex
from .signing import RSASigner,ECDSASigner,verify_signature
from .pdfgen import generate_signed_pdf
from .crud import create_contract,add_signature,get_contract

#Join CORS middleware if needed
from fastapi.middleware.cors import CORSMiddleware

load_dotenv()
CONTRACT_STORAGE=Path(os.getenv("CONTRACT_STORAGE","./contracts_storage")); CONTRACT_STORAGE.mkdir(exist_ok=True)
SIGNED_PDF_STORAGE=Path(os.getenv("SIGNED_PDF_STORAGE","./signed_pdfs")); SIGNED_PDF_STORAGE.mkdir(exist_ok=True)

app=FastAPI(title="Contract Signer")

@app.post("/upload")
async def upload(file:UploadFile=File(...), description:str=Form("")):
    data=await file.read(); cid=gen_id()
    fpath=CONTRACT_STORAGE/f"{cid}_{file.filename}"; fpath.write_bytes(data)
    await create_contract(cid,file.filename,str(fpath),description)
    return {"contract_id":cid,"file_name":file.filename}

@app.post("/sign")
async def sign(cid:str=Form(...), signer:str=Form(...), org:str=Form(...), algo:str=Form(...)):
    c=await get_contract(cid)
    if not c: raise HTTPException(404,"Not found")
    fhash=file_sha256_hex(c["file_path"]).encode()
    if algo=="rsa":
        s=RSASigner(); sig=s.sign(fhash); pub=s.export_public_pem(); stype="RSA-PSS"
    else:
        s=ECDSASigner(); sig=s.sign(fhash); pub=s.export_public_hex(); stype="ECDSA"
    await add_signature(cid,signer,org,stype,fhash.decode(),sig,pub)
    pdf=SIGNED_PDF_STORAGE/f"{cid}_{signer}_{stype}.pdf"
    generate_signed_pdf(c["file_path"],pdf,signer,org,sig,stype)
    return {"signed_pdf":pdf.name,"signature":sig,"public_key":pub}

@app.post("/verify")
async def verify(cid:str=Form(...), sig:str=Form(...), pubkey:str=Form(...), algo:str=Form(...)):
    c=await get_contract(cid)
    if not c: raise HTTPException(404,"Not found")
    fhash=file_sha256_hex(c["file_path"]).encode()
    ok=verify_signature(algo,sig,fhash,pubkey)
    return {"valid":ok}

@app.get("/download/{cid}")
async def download(cid:str):
    files=list(SIGNED_PDF_STORAGE.glob(f"{cid}_*.pdf"))
    if not files: raise HTTPException(404,"No signed PDF")
    latest=max(files,key=lambda f:f.stat().st_mtime)
    return FileResponse(latest,filename=latest.name)

@app.get("/contract/{cid}")
async def contract(cid:str):
    c=await get_contract(cid)
    if not c: raise HTTPException(404,"Not found")
    return c

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],  # hoặc ["*"] nếu muốn thoải mái
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)