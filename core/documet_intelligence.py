import os
from typing import Set, Any, Callable
from dotenv import load_dotenv
from azure.ai.documentintelligence.aio import DocumentIntelligenceClient
from azure.core.credentials import AzureKeyCredential
from azure.storage.blob import BlobClient
import asyncio

load_dotenv()

# Load Azure Document Intelligence endpoint and key from environment variables.
# Do not store credentials or secret keys in source code.
document_intelligence_endpoint = os.getenv('DOCUMENT_INTELLIGENCE_ENDPOINT')
document_intelligence_key = os.getenv('DOCUMENT_INTELLIGENCE_KEY')

def get_document(blob_url: str = "") -> bytes:
    """
    Returns an Annotated type for the document input.
    """
    blob_client = BlobClient.from_blob_url(blob_url)

    downloader = blob_client.download_blob()
    file_bytes = downloader.readall()
    print("Downloaded document from Blob Storage.")

    return file_bytes

# Define the tool function with a clear description
async def analyze_document_layout(
    document_url,
) -> str:
    """
    Analyzes a document using the Document Intelligence prebuilt-layout model
    and returns the extracted text, tables, and other structural information.
    """
    if not document_intelligence_endpoint or not document_intelligence_key:
        return "Error: Document Intelligence credentials are not configured."

    client = DocumentIntelligenceClient(
        endpoint=document_intelligence_endpoint,
        credential=AzureKeyCredential(document_intelligence_key)
    )

    async with client:
        print("Submitting document for analysis...")
        poller = await client.begin_analyze_document(
            model_id="prebuilt-layout", 
            body=get_document(document_url)
        )
        print("Analyzing document...")
        result = await poller.result()
        print("Document analysis complete.")
        return result.content
    

def analyze_document_layout_sync(document_url: str):
    return asyncio.run(analyze_document_layout(document_url))

    
function_analyze_document_layout: Set[Callable[..., Any]] = {
    analyze_document_layout_sync
}
