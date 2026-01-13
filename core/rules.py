from abc import ABC, abstractmethod

class RuleRegistry():
    _rules = {}

    @classmethod
    def register(cls, name, rules_class):
        """Regiter new rule"""
        cls._rules[name] = rules_class

    @classmethod
    def get_rule(cls,name):
        """Get Rule"""
        return cls._rules.get(name)
    
    @classmethod
    def get_all_rules(cls):
        """Get all rules"""
        return cls.get_rules



class BaseRule():

    def __init_subclass__(cls, *args, **kwargs):
       if hasattr(cls, 'name') and cls.name:
            RuleRegistry.register(cls.name, cls)

    @abstractmethod
    def evaluate(self, order) -> bool:
        """Evaluate the rule against an order"""
        pass

    @classmethod
    def check(cls, order) -> bool:
        """create instance and evaluate"""
        return cls().evaluate(order)
    


class MinTotal100Rule(BaseRule):
    """Rule 1: Order total  greater than 100"""
    name = "min_total_100"

    def evaluate(self, order) -> bool:
        return order.total > 100




class MinItems2Rule(BaseRule):
    """Rule 2: Order must have at least 2 items"""
    name = "min_items_2"

    def evaluate(self, order) -> bool:
        return order.items_count >= 2


class DivisibleBy5Rule(BaseRule):
    """Rule 3: Order total must be divisible by 5"""
    name = "divisible_by_5"

    def evaluate(self, order) -> bool:
        return order.total % 5 == 0