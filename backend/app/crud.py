from .db import get_pool

async def create_contract(cid, fname, fpath, desc=""):
    pool=await get_pool()
    async with pool.acquire() as c:
        await c.execute("INSERT INTO contracts(id,file_name,file_path,description) VALUES($1,$2,$3,$4)",cid,fname,fpath,desc)

async def add_signature(cid, signer, org, sig_type, fhash, sig, pubkey):
    pool=await get_pool()
    async with pool.acquire() as c:
        await c.execute("INSERT INTO signatures(contract_id,signer_name,organization,signature_type,file_hash,signature,public_key) VALUES($1,$2,$3,$4,$5,$6,$7)",
                        cid,signer,org,sig_type,fhash,sig,pubkey)

async def get_contract(cid):
    pool=await get_pool()
    async with pool.acquire() as c:
        row=await c.fetchrow("SELECT * FROM contracts WHERE id=$1",cid)
        if not row: return None
        sigs=await c.fetch("SELECT * FROM signatures WHERE contract_id=$1",cid)
        return dict(row,signatures=[dict(s) for s in sigs])
