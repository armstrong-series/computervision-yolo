# Mikel Broström 🔥 Yolo Tracking 🧾 AGPL-3.0 license

import subprocess
from importlib.metadata import PackageNotFoundError, version

from packaging.requirements import Requirement

from boxmot.utils import REQUIREMENTS, logger


class TestRequirements():

    def check_requirements(self):
        requirements = [Requirement(line.strip()) for line in REQUIREMENTS.read_text().splitlines() if line.strip()]
        self.check_packages(requirements)

    def check_packages(self, requirements, cmds=''):
        """Test that each required package is available."""
        # Ref: https://stackoverflow.com/a/45474387/

        s = ''  # missing packages
        for r in requirements:
            requirement = Requirement(str(r))
            package_name = requirement.name
            try:
                installed_version = version(package_name)
                if requirement.specifier and installed_version not in requirement.specifier:
                    raise PackageNotFoundError(
                        f"{package_name} {installed_version} does not satisfy {requirement.specifier}"
                    )
            except Exception as e:
                logger.error(f'{e}')
                s += f'"{requirement}" '
        if s:
            logger.warning(f'\nMissing packages: {s}\nAtempting installation...')
            try:
                subprocess.check_output(f'pip install --no-cache {s} {cmds}', shell=True, stderr=subprocess.STDOUT)
            except Exception as e:
                logger.error(e)
                exit()
            logger.success('All the missing packages were installed successfully')
