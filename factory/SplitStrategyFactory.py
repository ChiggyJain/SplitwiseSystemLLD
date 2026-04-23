
from enums.SplitType import SplitType
from strategy.EqualSplitStrategy import EqualSplitStrategy
from strategy.PercentageSplitStrategy import PercentageSplitStrategy

class SplitStrategyFactory:

    @staticmethod
    def getStrategy(split_type: SplitType):
        match (split_type):
            case "EQUAL":
                return EqualSplitStrategy()
            case "PERCENTAGE":
                return PercentageSplitStrategy()