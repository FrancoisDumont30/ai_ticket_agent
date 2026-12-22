from ai_ticket_agent.genai.chunking import chunk_text


# 1	Texte avec 2 sections ##
def test_section_number():

    texte = """
        # Title
        ## Question 1
        Answer 1

        ## Question 2
        Answer 2
        """

    result = chunk_text(texte, "chunking_test_1")

    assert len(result) == 2


# 2	Métadonnées, chaque chunk a une source, question, doc_title
def test_meta_data():

    texte = """
        # Title
        ## Question 1 
        Answer 1
        Answer 2
        """

    result = chunk_text(texte, "chunking_test_2")

    for c in result:
        assert c.metadata.get("doc_title") == "Title"
        assert c.metadata.get("question") == "Question 1"
        assert c.metadata.get("source") == "chunking_test_2"


# 3	Le page_content du premier chunk contient la question et le début de la réponse
def test_chunk_content():

    texte = """
        # Title
        ## Question 1 
        Answer 1
        """

    result = chunk_text(texte, "chunking_test_3")

    assert 'Question 1' in result[0].page_content
    assert 'Answer 1' in result[0].page_content



# 4	Texte sans ##
def test_text_without_headings(caplog):
    texte = """
        titre
        Question 1 
        Question 2"""
    with caplog.at_level("WARNING"):
        result = chunk_text(texte, "chunking_test_4")
        assert "Question 2" in result[0].page_content

        assert "A question is missing in document chunking_test_4" in caplog.text


# 5	Section sans réponse
def test_empty_response(caplog):
    texte = """
            ## Question 1 
            ## Question 2
            Answer 2"""

    with caplog.at_level("WARNING"):
        result = chunk_text(texte, "chunking_test_5")
        assert len(result) == 2
        assert "Question 2" in result[1].page_content
        assert "The document chunking_test_5 is not well formated" in caplog.text
