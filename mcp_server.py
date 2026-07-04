from mcp.server.fastmcp import FastMCP
from pydantic import Field

mcp = FastMCP("DocumentMCP", log_level="ERROR")


docs = {
    "deposition.md": "This deposition covers the testimony of Angela Smith, P.E.",
    "report.pdf": "The report details the state of a 20m condenser tower.",
    "financials.docx": "These financials outline the project's budget and expenditures.",
    "outlook.pdf": "This document presents the projected future performance of the system.",
    "plan.md": "The plan outlines the steps for the project's implementation.",
    "spec.txt": "These specifications define the technical requirements for the equipment.",
}

# TODO: Write a tool to read a doc

@mcp.tool(
    name ="get_specific_documents",
    description= "this tool hels to get the dopcuemnt using the documnt id"
)
def get_docs(doc_id:str = Field(description="this is the doc id for which")):
    if doc_id not in docs:
        raise ValueError(f"provded doc id {doc_id} is not valid")
    
    return docs[doc_id]

# TODO: Write a tool to edit a doc
@mcp.tool(
    name="edit_doc",
    description = "this tool is used to edit the document"
)
def edit_document(doc_id:str = Field(description="this is the doc id for which"),
                  old_content:str=Field(description="this is the old content that we want to replace"),
                  new_content:str=Field(description="this is the new content that we want to get replaced with")):
    if doc_id not in docs:
        raise ValueError(f"provded doc id {doc_id} is not valid")
    docs[doc_id].replace(old_content,new_content)
        
# TODO: Write a resource to return all doc id's
# TODO: Write a resource to return the contents of a particular doc
# TODO: Write a prompt to rewrite a doc in markdown format
# TODO: Write a prompt to summarize a doc


if __name__ == "__main__":
    mcp.run(transport="stdio")
