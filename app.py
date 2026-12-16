from fastapi import FastAPI
app=FastAPI(title='sath-agent')
@app.get('/api/health')
def h(): return {'status':'ok','node':'sath-agent'}
