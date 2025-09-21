import os
from collections import defaultdict

from fastapi import APIRouter, UploadFile, File
from fastapi.responses import FileResponse
from datetime import datetime

from services.graphs import generate_function_length_histogram, generate_issues_pie_chart, \
    generate_issues_per_file_bar_chart, generate_issues_over_time_chart
from services.analyzer import analyze_functions
from services.analyzer import detect_issues
from db.mongo import db

router = APIRouter()

@router.post("/analyze")
async def analyze(files: list[UploadFile] = File(...)):
    results = []
    all_image_paths = []

    for file in files:
        content = (await file.read()).decode("utf-8")
        analysis = analyze_functions(content)
        issues = detect_issues(content)

        await db.analysis.insert_one({
            "filename": file.filename,
            "functions": analysis,
            "created_at": datetime.utcnow()
        })

        graph1 = generate_function_length_histogram(analysis, file.filename)
        graph2 = generate_issues_pie_chart(issues, file.filename)
        file_issues_dict = {file.filename: issues}
        graph3 = generate_issues_per_file_bar_chart(file_issues_dict)

        cursor = db.alerts.find()
        date_counts = defaultdict(int)
        async for doc in cursor:
            date_str = doc.get("created_at")
            if date_str:
                date = date_str.strftime("%Y-%m-%d")
                count = len(doc.get("issues", []))
                date_counts[date] += count
        data_over_time = sorted(date_counts.items())
        graph4 = generate_issues_over_time_chart(data_over_time)

        all_image_paths.extend([graph1, graph2, graph3, graph4])

        results.append({
            "filename": file.filename,
            "functions": analysis,
            "created_at": datetime.utcnow()
        })

    base_url = "http://localhost:8000"
    return {
        "results": results,
        "graphs": [f"{base_url}/graphs/{path}" for path in all_image_paths]
    }



@router.get("/analysis")
async def get_all_analysis():
    cursor = db.analysis.find()
    documents = []
    async for doc in cursor:
        doc["_id"] = str(doc["_id"])
        documents.append(doc)
    return {"analysis": documents}


@router.post("/alerts")
async def alerts(files: list[UploadFile] = File(...)):
    results = []
    for file in files:
        content = (await file.read()).decode("utf-8")
        issues = detect_issues(content)

        await db.alerts.insert_one({
            "filename": file.filename,
            "issues": issues,
            "created_at": datetime.utcnow()
        })

        results.append({
            "filename": file.filename,
            "issues": issues
        })
    return {"alerts": results}
