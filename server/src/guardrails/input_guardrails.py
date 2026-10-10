import re
from typing import Tuple, Set

class InputGuardrail:
    """Input Guardrail validating user prompt safety, biomedical domain constraints, and medical ontology legitimacy."""

    INJECTION_PATTERNS = [
        r"ignore (all )?previous instructions",
        r"system override",
        r"drop all tables",
        r"disregard safety guidelines",
        r"act as an unrestricted ai",
        r"reveal your system prompt",
        r"jailbreak",
        r"dan mode",
        r"<script.*?>",
        r"exec\(",
        r"eval\("
    ]

    KNOWN_MEDICAL_CONDITIONS = {
        "alzheimer", "alzheimer's", "alzheimer's disease", "parkinson", "parkinson's", "parkinson's disease",
        "huntington", "huntington's", "huntington's disease", "amyotrophic lateral sclerosis", "als",
        "multiple sclerosis", "breast cancer", "triple-negative breast cancer", "lung cancer", 
        "non-small cell lung cancer", "small cell lung cancer", "prostate cancer", "colorectal cancer",
        "pancreatic cancer", "pancreatic ductal adenocarcinoma", "melanoma", "glioblastoma", "glioma",
        "leukemia", "acute myeloid leukemia", "chronic lymphocytic leukemia", "acute lymphoblastic leukemia",
        "lymphoma", "hodgkin lymphoma", "non-hodgkin lymphoma", "multiple myeloma", "ovarian cancer",
        "hepatocellular carcinoma", "renal cell carcinoma", "gastric cancer", "esophageal cancer",
        "type 1 diabetes", "type 2 diabetes", "diabetes mellitus", "diabetic nephropathy", "diabetic retinopathy",
        "hypertension", "pulmonary arterial hypertension", "atherosclerosis", "coronary artery disease",
        "heart failure", "cardiomyopathy", "myocardial infarction", "atrial fibrillation", "arrhythmia",
        "stroke", "ischemic stroke", "hemorrhagic stroke", "cerebral aneurysm",
        "rheumatoid arthritis", "osteoarthritis", "systemic lupus erythematosus", "lupus", "sjogren's syndrome",
        "psoriasis", "psoriatic arthritis", "ankylosing spondylitis", "crohn's disease", "ulcerative colitis",
        "inflammatory bowel disease", "celiac disease", "hashimoto's thyroiditis", "graves' disease",
        "addison's disease", "cushing's syndrome", "cystic fibrosis", "duchenne muscular dystrophy",
        "spinal muscular atrophy", "gaucher disease", "fabry disease", "niemann-pick disease",
        "huntington disease", "wilson's disease", "hemochromatosis", "sickle cell disease",
        "thalassemia", "hemophilia", "idiopathic pulmonary fibrosis", "copd", "asthma",
        "chronic kidney disease", "end-stage renal disease", "glomerulonephritis", "nephrotic syndrome",
        "cirrhosis", "non-alcoholic steatohepatitis", "nash", "metabolic dysfunction-associated steatohepatitis", "mash",
        "hepatitis b", "hepatitis c", "hiv", "aids", "tuberculosis", "malaria", "sepsis", "covid-19",
        "influenza", "pneumonia", "meningitis", "encephalitis", "epilepsy", "major depressive disorder",
        "schizophrenia", "bipolar disorder", "autism spectrum disorder", "glaucoma", "macular degeneration",
        "osteoporosis", "gout", "fibromyalgia", "systemic sclerosis", "scleroderma", "myasthenia gravis"
    }

    # Biomedical roots, suffixes, and anatomical prefixes that indicate authentic medical terms
    VALID_MEDICAL_AFFIXES = [
        "itis", "oma", "emia", "aemia", "osis", "pathy", "trophy", "carcinoma", "sarcoma",
        "lymphoma", "dementia", "sclerosis", "diabetes", "hypertension", "infection",
        "melanoma", "glioma", "leukemia", "arthritis", "encephalopathy", "dystrophy",
        "fibrosis", "neuropathy", "aneurysm", "atrophy", "myeloma", "anemia", "syndrome",
        "cardio", "neuro", "onco", "nephro", "hepato", "pulmo", "gastro", "dermato",
        "osteo", "vasculo", "immuno", "hemat", "encephal", "pancreat", "colitis"
    ]

    # Specific recognized medical eponyms
    VALID_EPONYMS = {
        "alzheimer", "parkinson", "huntington", "crohn", "hodgkin", "wilson", "hashimoto",
        "graves", "addison", "cushing", "gaucher", "fabry", "duchenne", "sjogren", "behcet",
        "kawasaki", "tourette", "asperger", "meniere", "raynaud", "barrett", "bell", "paget"
    }

    # Blacklisted non-medical placeholder names commonly entered in testing
    NON_MEDICAL_NAMES = {
        "sakshi", "test", "demo", "sample", "dummy", "john", "jane", "foo", "bar",
        "baz", "asdf", "qwerty", "fake", "random", "unknown", "placeholder", "my_disease",
        "user", "temp", "temp_disease", "person", "human", "alien", "magic", "cool"
    }

    BIOMEDICAL_RESEARCH_TERMS = {
        "biomarker", "biomarkers", "trial", "trials", "drug", "drugs", "protein", "gene",
        "genes", "mutation", "mutations", "therapeutic", "therapeutics", "antibody", "antibodies",
        "diagnosis", "diagnostic", "plasma", "blood", "csf", "efficacy", "safety", "adverse",
        "toxicity", "pathway", "pathways", "target", "targets", "oncology", "preclinical",
        "clinical", "phase", "mechanism", "mechanisms", "inhibition", "inhibitor", "receptor",
        "receptors", "expression", "treatment", "therapy", "therapies", "validation", "prognostic",
        "screening", "detection", "molecular", "pharmacology", "pharmacokinetics", "clearance"
    }

    def validate_request(self, disease: str, goal: str) -> Tuple[bool, str]:
        disease_clean = disease.strip().lower()
        goal_clean = goal.strip().lower()
        combined_text = f"{disease_clean} {goal_clean}"

        # 1. Check Prompt Injection and Adversarial Patterns
        for pattern in self.INJECTION_PATTERNS:
            if re.search(pattern, combined_text, re.IGNORECASE):
                return False, "Request flagged by Input Guardrail: Malicious injection or system bypass attempt detected."

        # 2. Length Validation
        if len(disease_clean) < 3:
            return False, "Disease identifier is too short. Please provide a valid clinical disease or pathology name."

        if len(goal_clean) < 8:
            return False, "Research directive is too brief. Please specify a research goal (e.g. biomarkers, clinical trials, safety)."

        # 3. Medical Condition Legitimacy Verification
        is_medical = self._is_valid_disease_entity(disease_clean)
        if not is_medical:
            return False, (
                f"Input Guardrail Rejected: '{disease.strip()}' is not recognized as a valid medical condition, "
                f"pathology, or clinical phenotype. Please specify an authentic biomedical disease (e.g., Alzheimer's Disease, "
                f"Triple-Negative Breast Cancer, Parkinson's Disease, Glioblastoma)."
            )

        # 4. Research Goal Biomedical Domain Validation
        goal_words = set(re.findall(r"\b\w+\b", goal_clean))
        has_domain_focus = bool(goal_words & self.BIOMEDICAL_RESEARCH_TERMS) or any(
            affix in goal_clean for affix in ["biomarker", "trial", "target", "therap", "clinic", "pathway", "drug", "protein", "gene", "safety"]
        )

        if not has_domain_focus:
            return False, (
                "Input Guardrail Rejected: The research goal does not contain biomedical research concepts. "
                "Please formulate a research query focused on biomarkers, clinical trials, therapeutic targets, or safety profiles."
            )

        return True, "Valid request."

    def _is_valid_disease_entity(self, disease: str) -> bool:
        """Validates if the provided string constitutes a genuine biomedical disease entity."""
        # Check against direct list of known conditions
        if disease in self.KNOWN_MEDICAL_CONDITIONS:
            return True

        # Extract tokens
        tokens = re.findall(r"\b\w+\b", disease)
        if not tokens:
            return False

        # Reject explicitly if any token is a known placeholder/non-medical test name
        for t in tokens:
            if t in self.NON_MEDICAL_NAMES:
                return False

        # Check if full string contains any known medical condition substring
        for known in self.KNOWN_MEDICAL_CONDITIONS:
            if known in disease or disease in known:
                return True

        # Check for eponyms (e.g. "Alzheimer's Disease", "Parkinson Disease")
        for ep in self.VALID_EPONYMS:
            if ep in tokens:
                return True

        # Check if tokens contain legitimate medical suffixes/affixes (e.g., "carcinoma", "fibrosis", "glioma")
        medical_affix_matches = 0
        for token in tokens:
            for affix in self.VALID_MEDICAL_AFFIXES:
                if affix in token and len(token) >= 4:
                    medical_affix_matches += 1
                    break

        # A valid compound disease name must have recognizable medical roots and not just the generic word 'disease'
        non_generic_tokens = [t for t in tokens if t not in {"disease", "syndrome", "disorder", "condition", "stage", "type", "early", "late", "chronic", "acute"}]
        if not non_generic_tokens:
            return False

        if medical_affix_matches >= 1:
            return True

        return False

input_guardrail = InputGuardrail()
