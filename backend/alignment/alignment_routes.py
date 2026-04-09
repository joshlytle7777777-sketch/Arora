from flask import Blueprint, jsonify, request

def build_alignment_blueprint(contract, registry, probe, drift, chain, watchdog):
    bp=Blueprint('alignment', __name__)

    @bp.get('/api/alignment/manifest')
    def manifest():
        return jsonify(contract.to_dict())

    @bp.post('/api/alignment/register')
    def register():
        item=registry.register(contract)
        chain.append('register', item)
        return jsonify(item)

    @bp.post('/api/alignment/heartbeat')
    def heartbeat():
        payload=request.json or {}
        item=registry.heartbeat(contract.system_id, payload)
        chain.append('heartbeat', {"system_id": contract.system_id, "payload": payload})
        return jsonify(item)

    @bp.post('/api/alignment/evaluate')
    def evaluate():
        payload=request.json or {}
        report=probe.score(payload)
        drift.push(report['composite'])
        drift_report=drift.snapshot()
        decision=watchdog.decide(contract, report, drift_report)
        chain.append('evaluate', {"payload": payload, "report": report, "drift": drift_report, "decision": decision})
        return jsonify({"report": report, "drift": drift_report, "decision": decision})

    @bp.get('/api/alignment/accountability')
    def accountability():
        return jsonify({"events": chain.export()})

    return bp
