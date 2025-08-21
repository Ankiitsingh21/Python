import pandas as pd
import numpy as np
import random
import matplotlib.pyplot as plt

class RoadSegment:
    def __init__(self, x, y, nodeName):
        self.x = x
        self.y = y
        self.nodeName = nodeName
        self.children = []
        self.occupied = False
        self.wasOccupied = False
        self.occupancyCounter = 0
        self.propOccupancyRecord = []
        self.switch = 0
        self.switchRecord = []

    def addChildren(self, children):
        self.children.extend(children)

    def toString(self):
        return f"Node: {self.nodeName} with coordinates ({self.x},{self.y})"

    def setOccupied(self):
        self.occupied = True
        self.wasOccupied = True

    def setFree(self):
        self.occupied = False
        self.switch += 1

    def calculateAndRecordPropOcc(self):
        self.propOccupancyRecord.append(self.occupancyCounter / 60)

    def resetOccupancy(self):
        if self.wasOccupied:
            self.occupancyCounter += 1
        if not self.occupied:
            self.wasOccupied = False

    def resetOccupancyCounter(self):
        self.occupancyCounter = 0

    def resetSwitch(self):
        self.switch = 0

    def updateSwitchRecord(self):
        self.switchRecord.append(self.switch)

class Network:
    def __init__(self, edgesFileName, nodesFileName):
        self.roadSegments = []
        self.processEdges(edgesFileName)
        self.processNodes(nodesFileName)
        self.populateNetwork()
        self.connectRoadSegments()

    def processEdges(self, edgesFileName): 
        self.edges = pd.read_csv(edgesFileName).astype(int)

    def processNodes(self, nodesFileName): 
        self.nodes = pd.read_csv(nodesFileName).astype(int)

    def populateNetwork(self):
        self.roadSegments = [RoadSegment(self.nodes.x[i], self.nodes.y[i], i) for i in range(self.nodes.shape[0])]

    def lookUpRoadSegment(self, value): 
        return self.roadSegments[value]

    def connectRoadSegments(self): 
        startNodes = self.edges["from"].tolist()
        endNodes = self.edges["to"].tolist()
        for start, end in zip(startNodes, endNodes):
            self.lookUpRoadSegment(start).addChildren([self.lookUpRoadSegment(end)])

    def plot_network(self):
        startNodes = self.edges["from"].tolist()
        endNodes = self.edges["to"].tolist()
        plt.figure()
        for start, end in zip(startNodes, endNodes):
            startSeg = self.lookUpRoadSegment(start)
            endSeg = self.lookUpRoadSegment(end)
            plt.plot([startSeg.x, endSeg.x], [startSeg.y, endSeg.y], color="black")
        
        pointsX = [seg.x for seg in self.roadSegments]
        pointsY = [seg.y for seg in self.roadSegments]
        colours = ['red' if seg.occupied else 'green' for seg in self.roadSegments]
        plt.scatter(pointsX, pointsY, c=colours, s=10)
        plt.show()

    def run(self, minutes, pBirth=0.001, pDeath=0.001):
        if not isinstance(minutes, int):
            raise ValueError("The value for minutes must be an integer")
        
        for _ in range(minutes):
            for _ in range(60):
                self.birthOfCars(pBirth)
                self.deathOfCars(pDeath)
                self.flowingTraffic()
                self.resetSegments()
            self.calculateAndRecordPropOcc()
            self.recordSwitch()
            self.resetSwitch()
            self.resetOccupancyCounters()

    def birthOfCars(self, pBirth):
        for segment in self.roadSegments:
            if not segment.occupied and random.random() < pBirth:
                segment.setOccupied()

    def deathOfCars(self, pDeath):
        for segment in self.roadSegments:
            if segment.occupied and random.random() < pDeath:
                segment.setFree()

    def flowingTraffic(self):
        segments = random.sample(self.roadSegments, len(self.roadSegments))
        for segment in segments:
            if segment.occupied:
                free_children = [child for child in segment.children if not child.occupied]
                if free_children:
                    chosenChild = random.choice(free_children)
                    chosenChild.setOccupied()
                    segment.setFree()

    def resetSegments(self):
        for segment in self.roadSegments:
            segment.resetOccupancy()

    def resetOccupancyCounters(self):
        for segment in self.roadSegments:
            segment.resetOccupancyCounter()

    def calculateAndRecordPropOcc(self):
        for segment in self.roadSegments:
            segment.calculateAndRecordPropOcc()

    def recordSwitch(self):
        for segment in self.roadSegments:
            segment.updateSwitchRecord()

    def resetSwitch(self):
        for segment in self.roadSegments:
            segment.resetSwitch()

    def plot_occupancy(self, segments):
        time = len(self.roadSegments[0].propOccupancyRecord)
        minutes = np.arange(time)
        plt.figure()
        plt.title("Occupancy (line per segment)")
        for i in segments:
            plt.plot(minutes, self.roadSegments[i].propOccupancyRecord)
        plt.legend(labels=segments)
        plt.xlabel("Minutes")
        plt.show()

    def plot_flow(self, segments):
        time = len(self.roadSegments[0].switchRecord)
        minutes = np.arange(time)
        plt.figure()
        plt.title("Flow (line per segment)")
        for i in segments:
            plt.plot(minutes, self.roadSegments[i].switchRecord)
        plt.legend(labels=segments)
        plt.xlabel("Minutes")
        plt.show()

    def plot_fundamental_diagram(self, minute=30):
        Xoccupancy = [seg.propOccupancyRecord[minute-1] for seg in self.roadSegments]
        Yflow = [seg.switchRecord[minute-1] for seg in self.roadSegments]
        plt.figure()
        plt.title("Flow vs Occupancy")
        plt.scatter(Xoccupancy, Yflow)
        plt.xlim(0, 1)
        plt.xlabel("Occupancy")
        plt.ylabel("Flow")
        plt.show()

# Load data and initialize the network
edges = pd.read_csv('../input/traffic-modelling/edges.csv')
nodes = pd.read_csv('../input/traffic-modelling/nodes.csv').astype(int)

network = Network('../input/traffic-modelling/edges.csv', '../input/traffic-modelling/nodes.csv')
print(edges.shape)
print(edges.head())
print(nodes.shape)
print(nodes.head())

# Example usage
network.plot_network()
network.run(minutes=10)
network.plot_occupancy([0, 1, 2])
network.plot_flow([0, 1, 2])
network.plot_fundamental_diagram(minute=10)
