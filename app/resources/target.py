from flask import request
from flask_restful import Resource
from sqlalchemy import func
from datetime import datetime
import pandas as pd

from ..database import db
from ..models import Target
from ..schemas import target_schema, targets_schema


# ========================
# CRUD
# ========================
class TargetListResource(Resource):
    def get(self):
        targets = Target.query.all()
        return targets_schema.dump(targets), 200

    def post(self):
        data = request.get_json()
        target = target_schema.load(data)
        db.session.add(target)
        db.session.commit()
        return target_schema.dump(target), 201


class TargetResource(Resource):
    def get(self, id):
        target = Target.query.get_or_404(id)
        return target_schema.dump(target), 200

    def put(self, id):
        target = Target.query.get_or_404(id)
        data = request.get_json()

        target.brand = data.get("brand", target.brand)
        target.region = data.get("region", target.region)
        target.target_amount = data.get("target_amount", target.target_amount)
        target.target_date = data.get("target_date", target.target_date)

        db.session.commit()
        return target_schema.dump(target), 200

    def delete(self, id):
        target = Target.query.get_or_404(id)
        db.session.delete(target)
        db.session.commit()
        return {"message": "Target deleted"}, 200


# ========================
# CSV Upload
# ========================
class TargetCSVUpload(Resource):
    def post(self):
        file = request.files.get("file")
        if not file:
            return {"message": "CSV file required"}, 400

        df = pd.read_csv(file)

        for _, row in df.iterrows():
            target = Target(
                brand=row["brand"],
                region=row["region"],
                target_amount=row["target_amount"],
                target_date=datetime.strptime(str(row["target_date"]), "%Y-%m-%d")
            )
            db.session.add(target)

        db.session.commit()
        return {"message": "CSV uploaded successfully"}, 201


# ========================
# Filter
# ========================
class TargetFilter(Resource):
    def get(self):
        brand = request.args.get("brand")
        region = request.args.get("region")

        query = Target.query
        if brand:
            query = query.filter(Target.brand == brand)
        if region:
            query = query.filter(Target.region == region)

        return targets_schema.dump(query.all()), 200


# ========================
# Summary
# ========================
class TargetSummary(Resource):
    def get(self):
        result = (
            db.session.query(
                Target.brand,
                func.sum(Target.target_amount).label("total_target")
            )
            .group_by(Target.brand)
            .all()
        )

        return [
            {"brand": r.brand, "total_target": float(r.total_target)}
            for r in result
        ], 200