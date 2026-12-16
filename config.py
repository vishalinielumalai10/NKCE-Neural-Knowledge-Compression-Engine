PROJECT_NAME = "NKCE"

PROJECT_FULL_NAME = (
    "Neural Knowledge Compression Engine"
)

VERSION = "0.1.0"

MODEL_CONFIG = {
    "embedding_dimension": 768,
    "latent_dimension": 128,
    "batch_size": 32,
    "learning_rate": 0.0001,
    "epochs": 50
}

COMPRESSION_CONFIG = {
    "quantization_enabled": True,
    "redundancy_reduction": True,
    "preserve_semantics": True
}

DEVICE = "cuda"