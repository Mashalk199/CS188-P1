# search.py
# ---------
# Licensing Information:  You are free to use or extend these projects for
# educational purposes provided that (1) you do not distribute or publish
# solutions, (2) you retain this notice, and (3) you provide clear
# attribution to UC Berkeley, including a link to http://ai.berkeley.edu.
# 
# Attribution Information: The Pacman AI projects were developed at UC Berkeley.
# The core projects and autograders were primarily created by John DeNero
# (denero@cs.berkeley.edu) and Dan Klein (klein@cs.berkeley.edu).
# Student side autograding was added by Brad Miller, Nick Hay, and
# Pieter Abbeel (pabbeel@cs.berkeley.edu).


"""
In search.py, you will implement generic search algorithms which are called by
Pacman agents (in searchAgents.py).
"""

import util

class SearchProblem:
    """
    This class outlines the structure of a search problem, but doesn't implement
    any of the methods (in object-oriented terminology: an abstract class).

    You do not need to change anything in this class, ever.
    """

    def getStartState(self):
        """
        Returns the start state for the search problem.
        """
        util.raiseNotDefined()

    def isGoalState(self, state):
        """
          state: Search state

        Returns True if and only if the state is a valid goal state.
        """
        util.raiseNotDefined()

    def getSuccessors(self, state):
        """
          state: Search state

        For a given state, this should return a list of triples, (successor,
        action, stepCost), where 'successor' is a successor to the current
        state, 'action' is the action required to get there, and 'stepCost' is
        the incremental cost of expanding to that successor.
        """
        util.raiseNotDefined()

    def getCostOfActions(self, actions):
        """
         actions: A list of actions to take

        This method returns the total cost of a particular sequence of actions.
        The sequence must be composed of legal moves.
        """
        util.raiseNotDefined()


def tinyMazeSearch(problem):
    """
    Returns a sequence of moves that solves tinyMaze.  For any other maze, the
    sequence of moves will be incorrect, so only use this for tinyMaze.
    """
    from game import Directions
    s = Directions.SOUTH
    w = Directions.WEST
    return  [s, s, w, s, w, w, s, w]

def depthFirstSearch(problem: SearchProblem):
    """
    Search the deepest nodes in the search tree first.

    Your search algorithm needs to return a list of actions that reaches the
    goal. Make sure to implement a graph search algorithm.

    To get started, you might want to try some of these simple commands to
    understand the search problem that is being passed in:

    print("Start:", problem.getStartState())
    print("Is the start a goal?", problem.isGoalState(problem.getStartState()))
    print("Start's successors:", problem.getSuccessors(problem.getStartState()))
    """
    "*** YOUR CODE HERE ***"

    actions = []

    # Node format: 
    # (State, Action to reach, stepCost to reach, Parent Node, Path Cost)

    # Declare node variable here
    node = (problem.getStartState(), None, 0, None, 0)
    # Stores the goal node, so that the full path of the solution can be found
    goal = None
    frontier = util.Stack()
    frontier.push(node)
    reached = {}

    # Continues until the priority queue is emptied
    while not frontier.isEmpty():
        # The node to be expanded
        node = frontier.pop()
        reached[node[0]] = node

        if problem.isGoalState(node[0]):
            # If we reach a goal, store the node in the goal variable
            goal = node
            break
        for child in problem.getSuccessors(node[0]):
            # If the child's state wasn't seen before, add it to reached, 
            # and attempt to explore it later. Any children already seen must already 
            # have been fully explored and don't need to be explored again.
            if child[0] not in reached:
                # For path cost, adds 1 to the parents total path cost
                childNode = (child[0], child[1], child[2], node, node[4] + 1)
                # Here we add to frontier and reached
                # Priority is given by the negative of the depth
                frontier.push(childNode)

    # Traverse the search graph from goal to initial state, by visiting each parent
    # until the node is the initial node with None parent
    while goal is not None and goal[3] is not None:
        # Store action
        actions.append(goal[1])
        goal = goal[3]
    # Reverse actions as they were added from goal to initial state
    actions.reverse()
    return actions

def breadthFirstSearch(problem: SearchProblem):
    """Search the shallowest nodes in the search tree first."""
    "*** YOUR CODE HERE ***"
    actions = []

    # Node format: 
    # (State, Action to reach, stepCost to reach, Parent Node, Path Cost)

    # Declare node variable here
    node = (problem.getStartState(), None, 0, None, 0)
    # Stores the goal node, so that the full path of the solution can be found
    goal = None
    frontier = util.PriorityQueue()
    frontier.push(node, 0)
    reached = { node[0]: node }

    # Continues until the priority queue is emptied
    while not frontier.isEmpty():

        # The node to be expanded
        node = frontier.pop()
        if problem.isGoalState(node[0]):
            # If we reach a goal, store the node in the goal variable
            goal = node
            break
        for child in problem.getSuccessors(node[0]):
            # If the child's state wasn't seen before, add it to reached, 
            # and attempt to explore it later. Any children already seen must already 
            # have been fully explored and don't need to be explored again.
            if child[0] not in reached:
                # For path cost, adds 1 to the parents total path cost
                childNode = (child[0], child[1], child[2], node, node[4] + 1)
                # Here we add to frontier and reached
                # Priority is given by the path cost
                frontier.push(childNode, childNode[4])
                reached[child[0]] = childNode
    print("IS DONE")

    # Traverse the search graph from goal to initial state, by visiting each parent
    # until the node is the initial node with None parent
    while goal is not None and goal[3] is not None:
        # Store action
        actions.append(goal[1])
        goal = goal[3]
    # Reverse actions as they were added from goal to initial state
    actions.reverse()
    return actions

def uniformCostSearch(problem: SearchProblem):
    """Search the node of least total cost first."""
    "*** YOUR CODE HERE ***"
    actions = []

    # Node format: 
    # (State, Action to reach, stepCost to reach, Parent Node, Path Cost)

    # Declare node variable here
    node = (problem.getStartState(), None, 0, None, 0)
    # Stores the goal node, so that the full path of the solution can be found
    goal = None
    frontier = util.PriorityQueue()
    frontier.push(node, 0)
    reached = { node[0]: node }

    # Continues until the priority queue is emptied
    while not frontier.isEmpty():
        # The node to be expanded
        node = frontier.pop()
        if problem.isGoalState(node[0]):
            # If we reach a goal, store the node in the goal variable
            goal = node
            break
        for child in problem.getSuccessors(node[0]):
            # If the child's state wasn't seen before, add it to reached, 
            # and attempt to explore it later. Any children already seen must already 
            # have been fully explored and don't need to be explored again.
            if child[0] not in reached or child[2] + node[4] < reached[child[0]][4]:
                # For path cost, adds 1 to the parents total path cost
                childNode = (child[0], child[1], child[2], node, node[4] + child[2])
                # Here we add to frontier and reached
                # Priority is given by the negative of the depth
                frontier.push(childNode, childNode[4])
                reached[child[0]] = childNode

    # Traverse the search graph from goal to initial state, by visiting each parent
    # until the node is the initial node with None parent
    while goal is not None and goal[3] is not None:
        # Store action
        actions.append(goal[1])
        goal = goal[3]
    # Reverse actions as they were added from goal to initial state
    actions.reverse()
    return actions

def nullHeuristic(state, problem=None):
    """
    A heuristic function estimates the cost from the current state to the nearest
    goal in the provided SearchProblem.  This heuristic is trivial.
    """
    return 0

def aStarSearch(problem: SearchProblem, heuristic=nullHeuristic):
    """Search the node that has the lowest combined cost and heuristic first."""
    "*** YOUR CODE HERE ***"
    actions = []

    # Node format: 
    # (State, Action to reach, stepCost to reach, Parent Node, Path Cost)

    # Declare node variable here
    node = (problem.getStartState(), None, 0, None, 0)
    # Stores the goal node, so that the full path of the solution can be found
    goal = None
    frontier = util.PriorityQueue()
    frontier.push(node, heuristic(node[0], problem))
    reached = { node[0]: node }

    # Continues until the priority queue is emptied
    while not frontier.isEmpty():
        # The node to be expanded
        node = frontier.pop()
        if problem.isGoalState(node[0]):
            # If we reach a goal, store the node in the goal variable
            goal = node
            break
        for child in problem.getSuccessors(node[0]):
            # If the child's state wasn't seen before, add it to reached, 
            # and attempt to explore it later. Any children already seen must already 
            # have been fully explored and don't need to be explored again.
            if child[0] not in reached or child[2] + node[4] < reached[child[0]][4]:
                # For path cost, adds 1 to the parents total path cost
                childNode = (child[0], child[1], child[2], node, node[4] + child[2])
                # Here we add to frontier and reached
                # Priority is given by the total path cost + the heuristic to reach the goal
                frontier.push(childNode, childNode[4] + heuristic(childNode[0], problem))
                reached[child[0]] = childNode

    # Traverse the search graph from goal to initial state, by visiting each parent
    # until the node is the initial node with None parent
    while goal is not None and goal[3] is not None:
        # Store action
        actions.append(goal[1])
        goal = goal[3]
    # Reverse actions as they were added from goal to initial state
    actions.reverse()
    return actions


# Abbreviations
bfs = breadthFirstSearch
dfs = depthFirstSearch
astar = aStarSearch
ucs = uniformCostSearch
