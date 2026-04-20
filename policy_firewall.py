"""
Policy Firewall
---------------
Blocks disallowed agent actions.
"""

class PolicyFirewall:
    def __init__(self, allowed_actions):
        self.allowed_actions = allowed_actions

    def validate(self, action):
        return action in self.allowed_actions
