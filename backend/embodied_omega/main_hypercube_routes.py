
from __future__ import annotations
from flask import Blueprint, jsonify
from .main_hypercube_connector_mesh import MainHypercubeConnectorMesh

def build_main_hypercube_blueprint() -> Blueprint:
    bp = Blueprint("main_hypercube_mesh", __name__, url_prefix="/api/main_hypercube")
    mesh = MainHypercubeConnectorMesh.load()

    @bp.get("/summary")
    def summary():
        return jsonify(mesh.summary())

    @bp.get("/connectors")
    def connectors():
        return jsonify({"items": mesh.items()})

    @bp.get("/axis/x/<int:value>")
    def axis_x(value: int):
        return jsonify({"items": mesh.by_axis("x", value)})

    @bp.get("/axis/y/<int:value>")
    def axis_y(value: int):
        return jsonify({"items": mesh.by_axis("y", value)})

    @bp.get("/axis/z/<int:value>")
    def axis_z(value: int):
        return jsonify({"items": mesh.by_axis("z", value)})

    @bp.get("/point/<point>")
    def point(point: str):
        return jsonify({"items": mesh.by_point(point)})

    return bp
