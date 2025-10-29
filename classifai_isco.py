#Create a vectoriser model
from classifai.vectorisers import HuggingFaceVectoriser
from classifai.indexers import VectorStore
my_vectoriser = HuggingFaceVectoriser(model_name="sentence-transformers/all-MiniLM-L6-v2")

vector = my_vectoriser.transform("ClassifAI_package is the best classification tool ever!")

print(vector.shape, type(vector))

my_vector_store = VectorStore(
    file_name="processed_data.csv",
    data_type="csv",
    embedder=my_vectoriser,
    batch_size=8,
    meta_data={'extra_column_1': int, 'extra_column_2': str},
    output_dir="my_vector_store"
)

your_vector_store.search("barber", n_results=5)