from dataclasses import dataclass, asdict
from typing import Dict, List, Any

@dataclass
class MonolithRegistry:
    source_name: str
    version_hint: str
    runtime_entrypoints: List[str]
    core_modules: List[str]
    ui_assets: List[str]
    installer_assets: List[str]
    exclusions: List[str]

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)


def build_monolith_registry() -> MonolithRegistry:
    return MonolithRegistry(
        source_name='OMEGA_KNOWLEDGE_MONOLITH',
        version_hint='v23.8',
        runtime_entrypoints=[
            'omega_infinity/app.py',
            'omega_infinity/app_eternal.py',
            'omega_infinity/run.sh',
            'omega_master_loader.sh',
        ],
        core_modules=[
            'omega_infinity/core/auth.py',
            'omega_infinity/core/llm_hub.py',
            'omega_infinity/core/canon_anchor.txt',
            'omega_infinity/core/soft_transistor.py',
            'server_qfractal_snippet.py',
        ],
        ui_assets=[
            'supermirror_omega_eternal.html',
            'omega_OLD/ui/shared/ask_omega.css',
            'omega_OLD/ui/shared/omega_nav.css',
        ],
        installer_assets=[
            'omega_master_installer.sh',
            'omega_command_center_install.sh',
            'install_omega_mirror_engine.sh',
        ],
        exclusions=[
            'install_omega_quantum_upgrade.sh',
            'soft quantum layer',
        ],
    )
