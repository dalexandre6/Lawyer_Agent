from pypdf import PdfReader


#route: C:/Users/dalex/Documents/DataSetsProjects/AI_Agents
def load_policy_pdf(file_path):
    print('..reading...')
    reader = PdfReader(file_path)
    text = ""

    for page in reader.pages:
        text += page.extract_text()
        text += "\n"

    return text



#route: C:/Users/dalex/Documents/DataSetsProjects/AI_Agents
# reader = PdfReader("C:/Users/dalex/Documents/DataSetsProjects/AI_Agents/Policy_Elephant_Bank.pdf")

# text = ""

# for page in reader.pages:
#     text += page.extract_text()
#     text += "\n"

# print(text)


