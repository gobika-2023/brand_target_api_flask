from flask_restful import Api
from .resources.target import (
    TargetListResource,
    TargetResource,
    TargetCSVUpload,
    TargetFilter,
    TargetSummary
)

def register_routes(app):
    api = Api(app)

    api.add_resource(TargetListResource, "/targets/")
    api.add_resource(TargetResource, "/targets/<int:id>")
    api.add_resource(TargetCSVUpload, "/targets/upload")
    api.add_resource(TargetFilter, "/targets/filter")
    api.add_resource(TargetSummary, "/targets/summary")