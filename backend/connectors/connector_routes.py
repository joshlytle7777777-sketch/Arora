
from __future__ import annotations
from flask import Blueprint, jsonify
from .connector_fabric import ConnectorFabric
from .adapter_stubs import request_shape
from .endpoint_verifier import verification_manifest

bp = Blueprint("connectors", __name__, url_prefix="/api/connectors")

@bp.get("/summary")
def summary():
    return jsonify(ConnectorFabric.load().summary())

@bp.get("/registry")
def registry():
    return jsonify(ConnectorFabric.load().data)

@bp.get("/all")
def all_connectors():
    return jsonify({"items": ConnectorFabric.load().all_connectors()})

@bp.get("/verified")
def verified():
    return jsonify(verification_manifest())

@bp.get("/shape/<connector_id>")
def shape(connector_id: str):
    return jsonify(request_shape(connector_id))
