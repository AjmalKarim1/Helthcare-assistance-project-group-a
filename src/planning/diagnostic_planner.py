"""
Diagnostic Planning Module
Uses NetworkX for symptom-to-diagnosis pathfinding and planning
"""

import networkx as nx
from typing import List, Dict, Any, Tuple


class DiagnosticPlanner:
    """
    Plans diagnostic pathway using graph-based search algorithms
    """
    
    def __init__(self, knowledge_base):
        """
        Initialize diagnostic planner
        
        Args:
            knowledge_base: KnowledgeBase instance
        """
        self.knowledge_base = knowledge_base
        self.graph = nx.DiGraph()
        self.build_knowledge_graph()
    
    def build_knowledge_graph(self):
        """Build knowledge graph from knowledge base"""
        # Add condition nodes
        for condition in self.knowledge_base.conditions:
            condition_id = condition['id']
            self.graph.add_node(
                condition_id,
                type='condition',
                name=condition['name'],
                category=condition['category']
            )
            
            # Add symptom nodes and edges
            for symptom in condition.get('symptoms', []):
                symptom_id = f"symptom_{symptom.replace(' ', '_')}"
                
                if not self.graph.has_node(symptom_id):
                    self.graph.add_node(
                        symptom_id,
                        type='symptom',
                        name=symptom
                    )
                
                # Create edge from symptom to condition
                self.graph.add_edge(symptom_id, condition_id, weight=1.0)
            
            # Add treatment nodes
            for treatment in condition.get('treatments', []):
                treatment_id = f"treatment_{treatment.replace(' ', '_')}"
                
                if not self.graph.has_node(treatment_id):
                    self.graph.add_node(
                        treatment_id,
                        type='treatment',
                        name=treatment
                    )
                
                # Create edge from condition to treatment
                self.graph.add_edge(condition_id, treatment_id, weight=1.0)
        
        print(f"Built knowledge graph: {len(self.graph.nodes)} nodes, {len(self.graph.edges)} edges")
    
    def find_diagnostic_path(self, symptoms: List[str]) -> List[Tuple[str, str]]:
        """
        Find diagnostic pathway from symptoms to conditions
        
        Args:
            symptoms (list): List of symptoms
            
        Returns:
            list: Diagnostic paths
        """
        paths = []
        
        for symptom in symptoms:
            symptom_id = f"symptom_{symptom.replace(' ', '_')}"
            
            if symptom_id in self.graph:
                # Find all conditions connected to this symptom
                for condition_id in self.graph.successors(symptom_id):
                    try:
                        path = nx.shortest_path(self.graph, symptom_id, condition_id)
                        paths.append((symptom, condition_id, path))
                    except nx.NetworkXNoPath:
                        continue
        
        return paths
    
    def find_treatment_plan(self, condition_id: str) -> List[str]:
        """
        Find treatment plan for a condition
        
        Args:
            condition_id (str): Condition ID
            
        Returns:
            list: Treatment options
        """
        treatments = []
        
        if condition_id in self.graph:
            for treatment_id in self.graph.successors(condition_id):
                node_data = self.graph.nodes[treatment_id]
                if node_data.get('type') == 'treatment':
                    treatments.append(node_data.get('name'))
        
        return treatments
    
    def get_related_conditions(self, condition_id: str) -> List[str]:
        """
        Find related conditions using graph analysis
        
        Args:
            condition_id (str): Condition ID
            
        Returns:
            list: Related condition IDs
        """
        if condition_id not in self.graph:
            return []
        
        related = set()
        
        # Find conditions that share symptoms
        for symptom_id in self.graph.predecessors(condition_id):
            for related_condition in self.graph.successors(symptom_id):
                if related_condition != condition_id:
                    related.add(related_condition)
        
        return list(related)
    
    def analyze_symptom_importance(self) -> Dict[str, float]:
        """
        Analyze symptom importance using centrality metrics
        
        Returns:
            dict: Symptom importance scores
        """
        # Calculate degree centrality
        centrality = nx.degree_centrality(self.graph)
        
        # Filter for symptoms only
        symptom_importance = {}
        for node_id, score in centrality.items():
            node_data = self.graph.nodes[node_id]
            if node_data.get('type') == 'symptom':
                symptom_name = node_data.get('name')
                symptom_importance[symptom_name] = score
        
        return symptom_importance
    
    def visualize_graph(self, output_path: str = None):
        """
        Create a visualization of the knowledge graph
        
        Args:
            output_path (str): Path to save visualization
        """
        try:
            import matplotlib.pyplot as plt
            
            plt.figure(figsize=(15, 10))
            
            # Color nodes by type
            node_colors = []
            for node in self.graph.nodes():
                node_type = self.graph.nodes[node].get('type')
                if node_type == 'symptom':
                    node_colors.append('lightblue')
                elif node_type == 'condition':
                    node_colors.append('lightcoral')
                else:
                    node_colors.append('lightgreen')
            
            # Draw graph
            pos = nx.spring_layout(self.graph, k=0.5, iterations=50)
            nx.draw(
                self.graph,
                pos,
                node_color=node_colors,
                node_size=500,
                font_size=8,
                with_labels=False,
                arrows=True
            )
            
            plt.title("Mental Health Knowledge Graph")
            
            if output_path:
                plt.savefig(output_path, dpi=300, bbox_inches='tight')
                print(f"Graph visualization saved to {output_path}")
            else:
                plt.show()
            
            plt.close()
            
        except ImportError:
            print("Matplotlib not available for visualization")

