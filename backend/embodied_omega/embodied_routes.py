from flask import Blueprint, jsonify
from .canonical_embodied_omega import build_embodied_omega_config
from .soft_transistor_binding import build_binding_report
from .command_center_registry import build_command_center_registry


def build_embodied_blueprint() -> Blueprint:
    bp = Blueprint("embodied_omega", __name__, url_prefix="/api/embodied_omega")
    cfg = build_embodied_omega_config()

    @bp.get("/config")
    def config_view():
        return jsonify(cfg.to_dict())

    @bp.get("/binding")
    def binding_view():
        return jsonify(build_binding_report())

    @bp.get("/command_center")
    def command_center_view():
        return jsonify(build_command_center_registry())

    return bp
