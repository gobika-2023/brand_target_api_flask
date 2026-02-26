from flask_marshmallow import Marshmallow
from .models import Target

ma = Marshmallow()

class TargetSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = Target
        load_instance = True

target_schema = TargetSchema()
targets_schema = TargetSchema(many=True)