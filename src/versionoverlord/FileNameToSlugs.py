
from typing import List

from logging import Logger
from logging import getLogger

from pathlib import Path

from versionoverlord.Common import AdvancedSlug
from versionoverlord.Common import AdvancedSlugs
from versionoverlord.Common import extractPackageName


class FileNameToSlugs:
    def __init__(self, path: Path):
        self.logger: Logger = getLogger(__name__)

        self._fqFileName: Path = path

    def getSlugs(self) -> AdvancedSlugs:

        advancedSlugs: AdvancedSlugs = AdvancedSlugs([])
        for line in self._fqFileName.read_text().splitlines():
            if not line.strip():
                continue

            splitSlug:    List[str]    = [part.strip() for part in line.split(',')]
            advancedSlug: AdvancedSlug = AdvancedSlug()
            advancedSlug.slug = splitSlug[0]
            if len(splitSlug) > 1:
                advancedSlug.packageName = splitSlug[1]
            else:
                advancedSlug.packageName = extractPackageName(slug=advancedSlug.slug)
            advancedSlugs.append(advancedSlug)

        return advancedSlugs
