"""
Network Simulator
"""

import random


class NetworkSimulator:

    def __init__(

        self,

        nodes

    ):

        self.nodes = nodes

    def random_sender(self):

        return random.choice(

            self.nodes

        )

    def random_receiver(self):

        return random.choice(

            self.nodes

        )
