"""
VisionGuard AI

PPE Compliance Checker
"""


class ComplianceChecker:
    """Calculates PPE compliance."""

    REQUIRED_PPE = [
        "helmet",
        "vest",
        "gloves",
        "boots",
    ]

    def calculate_score(self, detected_classes):
        """
        Calculate PPE safety score.
        """

        score = 0

        for item in self.REQUIRED_PPE:
            if item in detected_classes:
                score += 25

        return score

    def get_missing_items(self, detected_classes):
        """
        Return missing PPE items.
        """

        missing = []

        for item in self.REQUIRED_PPE:
            if item not in detected_classes:
                missing.append(item)

        return missing

    def is_compliant(self, detected_classes):
        """
        Return True if all PPE is detected.
        """

        return len(self.get_missing_items(detected_classes)) == 0