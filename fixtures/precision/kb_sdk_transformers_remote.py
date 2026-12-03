# KB-backfill (sdk group): transformers trust_remote_code is outside the smolagents rule.
from transformers import AutoModel

model = AutoModel.from_pretrained("someone/model", trust_remote_code=True)  # EXPECT_NONE:scope.kb.unsafe-model-or-data-load-smolagents
