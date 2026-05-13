import pickle
import numpy as np

# Create dummy data
num_classes = 29
num_samples_per_class = 100
all_graphs = []
all_labels = []

for label in range(num_classes):
    for i in range(num_samples_per_class):
        # Dummy graph: 50 nodes, 100 edges
        nodes = np.random.rand(50, 3)
        edges = np.random.randint(0, 50, (2, 100))
        node_types = np.random.randint(0, 4, 50)
        graph = {'nodes': nodes, 'edges': edges, 'node_types': node_types}
        all_graphs.append(graph)
        all_labels.append(label)

data = {
    'graphs': all_graphs,
    'labels': np.array(all_labels),
    'label_names': [chr(65+i) if i < 26 else ('del' if i==26 else ('nothing' if i==27 else 'space')) for i in range(29)]
}

with open('data/preprocessed_asl_train.pkl', 'wb') as f:
    pickle.dump(data, f)

print('Dummy data created')