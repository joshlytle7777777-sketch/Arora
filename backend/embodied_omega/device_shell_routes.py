from flask import Blueprint, jsonify, request
from .device_field_config import build_device_field_config
from .device_field_processor import process_device_field

def build_device_shell_blueprint() -> Blueprint:
    bp = Blueprint("device_shell", __name__)

    @bp.get("/api/embodied_omega/device_field_config")
    def device_field_config_view():
        return jsonify(build_device_field_config().to_dict())

    @bp.get("/api/embodied_omega/device_field_status")
    def device_field_status_view():
        gen = float(request.args.get("generator_divergence", 0.0))
        crit = float(request.args.get("critic_divergence", 0.0))
        safety = request.args.get("safety_contradiction", "false").lower() == "true"
        return jsonify(process_device_field(gen, crit, safety))

    return bp
