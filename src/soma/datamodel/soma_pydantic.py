from __future__ import annotations

import re
import sys
from datetime import (
    date,
    datetime,
    time
)
from decimal import Decimal
from enum import Enum
from typing import (
    Any,
    ClassVar,
    Literal,
    Optional,
    Union
)

from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    RootModel,
    SerializationInfo,
    SerializerFunctionWrapHandler,
    field_validator,
    model_serializer
)


metamodel_version = "1.12.0"
version = "None"


class ConfiguredBaseModel(BaseModel):
    model_config = ConfigDict(
        serialize_by_alias = True,
        validate_by_name = True,
        validate_assignment = True,
        validate_default = True,
        extra = "forbid",
        arbitrary_types_allowed = True,
        use_enum_values = True,
        strict = False,
    )





class LinkMLMeta(RootModel):
    root: dict[str, Any] = {}
    model_config = ConfigDict(frozen=True)

    def __getattr__(self, key:str):
        return getattr(self.root, key)

    def __getitem__(self, key:str):
        return self.root[key]

    def __setitem__(self, key:str, value):
        self.root[key] = value

    def __contains__(self, key:str) -> bool:
        return key in self.root


linkml_meta = LinkMLMeta({'default_prefix': 'soma',
     'default_range': 'string',
     'description': 'A LinkML data model for representing biological assays, '
                    'measurements, and experimental protocols in the context of '
                    'outcomes research. The schema is centered around ASSAYS that '
                    'inform on Key Events in Adverse Outcome Pathways (AOPs), with '
                    'named slots for specific measurements.\n'
                    'This is the main entry point that imports the AOP framework, '
                    'assay base schema, and domain-specific assay microschemas.',
     'id': 'https://w3id.org/EHS-Data-Standards/soma',
     'imports': ['linkml:types',
                 'evidence',
                 'aop_framework',
                 'assay_base',
                 'assay_microschemas',
                 'dosimetry'],
     'license': 'MIT',
     'name': 'soma',
     'prefixes': {'CHEBI': {'prefix_prefix': 'CHEBI',
                            'prefix_reference': 'http://purl.obolibrary.org/obo/CHEBI_'},
                  'CL': {'prefix_prefix': 'CL',
                         'prefix_reference': 'http://purl.obolibrary.org/obo/CL_'},
                  'DOI': {'prefix_prefix': 'DOI',
                          'prefix_reference': 'https://doi.org/'},
                  'ECTO': {'prefix_prefix': 'ECTO',
                           'prefix_reference': 'http://purl.obolibrary.org/obo/ECTO_'},
                  'ENVO': {'prefix_prefix': 'ENVO',
                           'prefix_reference': 'http://purl.obolibrary.org/obo/ENVO_'},
                  'GO': {'prefix_prefix': 'GO',
                         'prefix_reference': 'http://purl.obolibrary.org/obo/GO_'},
                  'HP': {'prefix_prefix': 'HP',
                         'prefix_reference': 'http://purl.obolibrary.org/obo/HP_'},
                  'NCBITaxon': {'prefix_prefix': 'NCBITaxon',
                                'prefix_reference': 'http://purl.obolibrary.org/obo/NCBITaxon_'},
                  'OBI': {'prefix_prefix': 'OBI',
                          'prefix_reference': 'http://purl.obolibrary.org/obo/OBI_'},
                  'PATO': {'prefix_prefix': 'PATO',
                           'prefix_reference': 'http://purl.obolibrary.org/obo/PATO_'},
                  'PMID': {'prefix_prefix': 'PMID',
                           'prefix_reference': 'http://www.ncbi.nlm.nih.gov/pubmed/'},
                  'QUDT': {'prefix_prefix': 'QUDT',
                           'prefix_reference': 'http://qudt.org/vocab/unit/'},
                  'UBERON': {'prefix_prefix': 'UBERON',
                             'prefix_reference': 'http://purl.obolibrary.org/obo/UBERON_'},
                  'UCUM': {'prefix_prefix': 'UCUM',
                           'prefix_reference': 'http://unitsofmeasure.org/'},
                  'UO': {'prefix_prefix': 'UO',
                         'prefix_reference': 'http://purl.obolibrary.org/obo/UO_'},
                  'aop_framework': {'prefix_prefix': 'aop_framework',
                                    'prefix_reference': 'https://w3id.org/EHS-Data-Standards/aop_framework/'},
                  'assay_base': {'prefix_prefix': 'assay_base',
                                 'prefix_reference': 'https://w3id.org/EHS-Data-Standards/assay_base/'},
                  'assay_microschemas': {'prefix_prefix': 'assay_microschemas',
                                         'prefix_reference': 'https://w3id.org/EHS-Data-Standards/assay_microschemas/'},
                  'biolink': {'prefix_prefix': 'biolink',
                              'prefix_reference': 'https://w3id.org/biolink/'},
                  'dcterms': {'prefix_prefix': 'dcterms',
                              'prefix_reference': 'http://purl.org/dc/terms/'},
                  'dosimetry': {'prefix_prefix': 'dosimetry',
                                'prefix_reference': 'https://w3id.org/EHS-Data-Standards/dosimetry/'},
                  'evidence': {'prefix_prefix': 'evidence',
                               'prefix_reference': 'https://w3id.org/EHS-Data-Standards/evidence/'},
                  'linkml': {'prefix_prefix': 'linkml',
                             'prefix_reference': 'https://w3id.org/linkml/'},
                  'owg': {'prefix_prefix': 'owg',
                          'prefix_reference': 'https://w3id.org/EHS-Data-Standards/soma/'},
                  'schema': {'prefix_prefix': 'schema',
                             'prefix_reference': 'http://schema.org/'},
                  'soma': {'prefix_prefix': 'soma',
                           'prefix_reference': 'https://w3id.org/EHS-Data-Standards/soma/'}},
     'see_also': ['https://EHS-Data-Standards.github.io/soma'],
     'source_file': 'src/soma/schema/soma.yaml',
     'title': 'SOMA Schema'} )

class EvidenceItemSupportEnum(str, Enum):
    """
    Which way the cited evidence points relative to the claim. Direction only — it says nothing about how strong the evidence is.
    """
    Supports = "SUPPORT"
    """
    The quoted evidence supports the claim
    """
    Refutes = "REFUTE"
    """
    The quoted evidence contradicts the claim
    """
    No_evidence = "NO_EVIDENCE"
    """
    The cited publication turned out not to contain evidence relevant to the claim
    """


class ArticleSectionEnum(str, Enum):
    """
    The section of a publication a piece of extracted data came from. Matches the standard structure of a research article; use figure_caption or table when the quote is the caption/legend text itself rather than narrative prose.
    """
    Abstract = "abstract"
    """
    The paper's abstract
    """
    Introduction = "introduction"
    """
    Introduction or background section
    """
    Methods = "methods"
    """
    Materials and methods. Doses and conditions quoted from here describe how the experiment was set up (or how reagents were stored), not necessarily what was tested — prefer Results-cited values when both exist.
    """
    Results = "results"
    """
    Results section, including combined results-and-discussion sections
    """
    Discussion = "discussion"
    """
    Discussion or conclusions section
    """
    Figure_caption = "figure_caption"
    """
    The caption/legend text of a figure. Pair with figure_reference to name which figure.
    """
    Table = "table"
    """
    A table or its caption. Pair with figure_reference to name which table.
    """
    Supplementary_material = "supplementary"
    """
    Supplementary text, figures, or tables
    """


class EvidenceSourceEnum(str, Enum):
    """
    The kind of study the cited publication reports.
    """
    Human_clinical = "HUMAN_CLINICAL"
    """
    Human observations: patients, cohorts, case reports, clinical trials, epidemiology
    """
    Model_organism = "MODEL_ORGANISM"
    """
    In vivo animal evidence: mouse, rat, other non-human animal models
    """
    In_vitro_SOLIDUS_ex_vivo = "IN_VITRO"
    """
    Cell culture, air-liquid interface cultures, organoids, tissue slices, biochemical assays
    """
    Computational = "COMPUTATIONAL"
    """
    In silico or modeling studies, even when they use clinical data as input
    """
    Other = "OTHER"
    """
    Evidence not fitting the categories above
    """


class BiologicalActionEnum(str, Enum):
    """
    Types of biological changes or actions in key events.
    """
    increased = "increased"
    """
    Increased level or activity
    """
    decreased = "decreased"
    """
    Decreased level or activity
    """
    altered = "altered"
    """
    Altered function or state (not quantitative)
    """
    impaired = "impaired"
    """
    Impaired function
    """
    disrupted = "disrupted"
    """
    Disrupted process or structure
    """
    activated = "activated"
    """
    Activated process or pathway
    """
    inhibited = "inhibited"
    """
    Inhibited process or pathway
    """


class BiologicalOrganizationLevelEnum(str, Enum):
    """
    Levels of biological organization for key events.
    """
    molecular = "molecular"
    """
    Molecular level (genes, proteins, metabolites)
    """
    cellular = "cellular"
    """
    Cellular level (cell function, signaling)
    """
    tissue = "tissue"
    """
    Tissue level (tissue structure, function)
    """
    organ = "organ"
    """
    Organ level (organ function)
    """
    organism = "organism"
    """
    Whole organism level (systemic effects)
    """
    population = "population"
    """
    Population level (ecological effects)
    """


class EvidenceSupportEnum(str, Enum):
    """
    Levels of evidence support for key event relationships.
    """
    strong = "strong"
    """
    Strong empirical support with mechanistic understanding
    """
    moderate = "moderate"
    """
    Moderate support with some mechanistic evidence
    """
    weak = "weak"
    """
    Limited evidence or indirect support
    """
    not_specified = "not_specified"
    """
    Evidence level not specified
    """


class QuantitativeUnderstandingEnum(str, Enum):
    """
    Levels of quantitative understanding for key event relationships.
    """
    high = "high"
    """
    Response-response relationship well characterized
    """
    moderate = "moderate"
    """
    Some quantitative data available
    """
    low = "low"
    """
    Limited quantitative understanding
    """
    not_specified = "not_specified"
    """
    Quantitative understanding not specified
    """


class OutcomeLevelEnum(str, Enum):
    """
    Levels at which adverse outcomes manifest.
    """
    individual = "individual"
    """
    Adverse outcome in an individual organism
    """
    population = "population"
    """
    Adverse outcome at the population level
    """


class CellTypeTerm(str):
    """
    A cell type term from the Cell Ontology (CL), under "cell".
    """
    pass


class AnatomicalEntityTerm(str):
    """
    An anatomical term from UBERON, under "anatomical entity".
    """
    pass


class ChemicalEntityTerm(str):
    """
    A chemical entity from CHEBI or an exposure concept from ECTO. No branch constraint because two ontologies are allowed — the validator still checks the term exists and the label matches.
    """
    pass


class SpeciesTerm(str):
    """
    A species from the NCBI Taxonomy. No branch constraint — the validator checks the term exists and the label matches.
    """
    pass


class UnitTerm(str):
    """
    A unit of measurement from UO (UCUM/QUDT/STATO ids are also allowed by the Unit class but are not label-checked). No branch constraint.
    """
    pass


class SampleTypeEnum(str, Enum):
    """
    Types of biological samples for in vivo assays.
    """
    urine = "urine"
    """
    Urine sample
    """
    blood = "blood"
    """
    Blood sample
    """
    sputum = "sputum"
    """
    Induced or spontaneous sputum
    """
    balf = "balf"
    """
    Bronchoalveolar lavage fluid
    """
    nasal_epithelium = "nasal_epithelium"
    """
    Nasal epithelial sample
    """
    bronchial_epithelium = "bronchial_epithelium"
    """
    Bronchial epithelial sample
    """
    exhaled_breath_condensate = "exhaled_breath_condensate"
    """
    Exhaled breath condensate
    """
    biopsy = "biopsy"
    """
    Tissue biopsy
    """
    sweat = "sweat"
    """
    Sweat sample
    """


class CellCultureGrowthModeEnum(str, Enum):
    """
    Cell culture growth modes.
    """
    adherent = "adherent"
    """
    Cells grow attached to a surface
    """
    suspension = "suspension"
    """
    Cells grow suspended in culture medium
    """
    air_liquid_interface = "air_liquid_interface"
    """
    Cells cultured at air-liquid interface (ALI)
    """
    three_dimensional = "three_dimensional"
    """
    Cells grown in 3D matrix or scaffold
    """
    organoid = "organoid"
    """
    Self-organizing 3D tissue culture
    """
    spheroid = "spheroid"
    """
    Spherical cellular aggregates
    """


class SubstrateTypeEnum(str, Enum):
    """
    Types of cell culture substrates.
    """
    plastic = "plastic"
    """
    Standard tissue culture-treated plastic
    """
    collagen_coated = "collagen_coated"
    """
    Collagen-coated surface
    """
    matrigel = "matrigel"
    """
    Basement membrane matrix
    """
    fibronectin_coated = "fibronectin_coated"
    """
    Fibronectin-coated surface
    """
    laminin_coated = "laminin_coated"
    """
    Laminin-coated surface
    """
    transwell_insert = "transwell_insert"
    """
    Permeable support for ALI culture
    """
    hydrogel = "hydrogel"
    """
    Three-dimensional hydrogel matrix
    """
    glass = "glass"
    """
    Glass surface or coverslip
    """
    pdms = "pdms"
    """
    Polydimethylsiloxane (microfluidics)
    """


class SupplementTypeEnum(str, Enum):
    """
    Categories of cell culture medium supplements.
    """
    growth_factor = "growth_factor"
    """
    Proteins that stimulate cell growth
    """
    antibiotic = "antibiotic"
    """
    Antimicrobial substances
    """
    antifungal = "antifungal"
    """
    Antifungal agents
    """
    hormone = "hormone"
    """
    Signaling molecules
    """
    vitamin = "vitamin"
    """
    Essential vitamins
    """
    amino_acid = "amino_acid"
    """
    Amino acid supplements
    """
    lipid = "lipid"
    """
    Lipid supplements
    """
    trace_element = "trace_element"
    """
    Essential trace elements
    """
    attachment_factor = "attachment_factor"
    """
    Factors promoting cell attachment
    """
    differentiation_factor = "differentiation_factor"
    """
    Factors promoting cell differentiation
    """


class ExperimentalGroupEnum(str, Enum):
    """
    The role of an experimental group in a study design, used to mark each per-condition output record.
    """
    control = "control"
    """
    Untreated or unexposed control group
    """
    vehicle_control = "vehicle_control"
    """
    Control group receiving the vehicle/carrier only
    """
    baseline = "baseline"
    """
    Pre-exposure or pre-treatment measurement of the same subjects
    """
    treated = "treated"
    """
    Group receiving the exposure or treatment
    """
    recovery = "recovery"
    """
    Post-exposure recovery period measurement
    """
    sham = "sham"
    """
    Sham-treated control group
    """


class CentralTendencyEnum(str, Enum):
    """
    What kind of central value a reported number represents.
    """
    mean = "mean"
    """
    Arithmetic mean
    """
    median = "median"
    """
    Median
    """
    geometric_mean = "geometric_mean"
    """
    Geometric mean
    """
    single_value = "single_value"
    """
    A single measurement, not an aggregate
    """


class VariabilityTypeEnum(str, Enum):
    """
    Kinds of variability or uncertainty reported around a value.
    """
    standard_deviation = "standard_deviation"
    """
    Standard deviation (SD)
    """
    standard_error = "standard_error"
    """
    Standard error of the mean (SEM)
    """
    confidence_interval_95 = "confidence_interval_95"
    """
    95% confidence interval
    """
    confidence_interval_other = "confidence_interval_other"
    """
    Confidence interval at a level other than 95%
    """
    range = "range"
    """
    Minimum-maximum range of observed values
    """
    interquartile_range = "interquartile_range"
    """
    Interquartile range (IQR)
    """


class ChangeTypeEnum(str, Enum):
    """
    Forms in which a change relative to control can be expressed.
    """
    absolute_difference = "absolute_difference"
    """
    Treated minus control, in the measurement's own unit
    """
    percent_change = "percent_change"
    """
    Change as a percentage of the control value
    """
    fold_change = "fold_change"
    """
    Treated divided by control, expressed as fold
    """
    ratio = "ratio"
    """
    Ratio of treated to control
    """


class ChangeDirectionEnum(str, Enum):
    """
    Direction of a change in the treated group relative to control.
    """
    increased = "increased"
    """
    Treated value is higher than control
    """
    decreased = "decreased"
    """
    Treated value is lower than control
    """
    no_change = "no_change"
    """
    No meaningful difference from control
    """


class DerivationEnum(str, Enum):
    """
    Provenance of an analysis-layer value.
    """
    reported_in_paper = "reported_in_paper"
    """
    The value was stated directly in the publication
    """
    computed = "computed"
    """
    The value was calculated from extracted values
    """


class AssayContextCapabilityEnum(str, Enum):
    """
    Indicates what experimental contexts an assay class supports. Used to constrain valid study_subject types and enable context-appropriate slots.
    """
    in_vitro_only = "in_vitro_only"
    """
    Assay can only be performed in vitro (cell cultures, tissue slices, organoids, etc.)
    """
    in_vivo_only = "in_vivo_only"
    """
    Assay can only be performed in vivo (requires samples from or measurements on living human or animal subjects)
    """
    in_vitro_or_in_vivo = "in_vitro_or_in_vivo"
    """
    Assay can be performed in either in vitro or in vivo contexts depending on the experimental design
    """


class CiliaryMotionPatternEnum(str, Enum):
    """
    Patterns of ciliary motion.
    """
    coordinated = "coordinated"
    """
    Normal coordinated beating pattern
    """
    dyskinetic = "dyskinetic"
    """
    Abnormal dyskinetic motion
    """
    immotile = "immotile"
    """
    Non-motile/static cilia
    """
    rotational = "rotational"
    """
    Rotational motion pattern
    """
    stiff = "stiff"
    """
    Stiff/rigid beating
    """


class DirectionalityEnum(str, Enum):
    """
    Directionality of mucociliary transport.
    """
    normal = "normal"
    """
    Normal directed transport
    """
    reversed = "reversed"
    """
    Reversed transport direction
    """
    absent = "absent"
    """
    No directed transport
    """
    variable = "variable"
    """
    Variable/inconsistent direction
    """


class ModelTypeEnum(str, Enum):
    """
    Working-group split between calculation workflows and value-generating programs (Bell, Dec 2026).
    """
    Mathematical_model = "MATHEMATICAL_MODEL"
    """
    A calculation or workflow used to compute a concentration or dose (MPPD, HTTK, a reverse-dosimetry calculation).
    """
    Computational_model = "COMPUTATIONAL_MODEL"
    """
    A program that generates a parameter value (OPERA, EPI Suite, a QSAR tool).
    """
    Other = "OTHER"
    """
    A model type not fitting the two categories above.
    """


class ValueProvenanceEnum(str, Enum):
    """
    Where a value came from. Mirrors the Information Origin rows of the working group's schema-inputs workbook. Never infer the negative: an unmentioned value that the model must have filled in is MODEL_DEFAULT (or INFERRED when reconstructed), not ASSUMED.
    """
    Reported = "REPORTED"
    """
    Stated in the source document.
    """
    Directly_measured = "DIRECTLY_MEASURED"
    """
    Measured in the study (e.g., plethysmography ventilation values), with the method stated.
    """
    Calculated_SOLIDUS_derived = "CALCULATED"
    """
    Computed from other reported values.
    """
    Assumed = "ASSUMED"
    """
    Explicitly assumed by the source or the modeler.
    """
    Model_default = "MODEL_DEFAULT"
    """
    The model's built-in value, used because none was supplied.
    """
    Inferred = "INFERRED"
    """
    Reconstructed from context (e.g., species implies an airway morphometry; "rainbow trout" implies a species).
    """
    Constant = "CONSTANT"
    """
    A physical constant not expected to be surfaced in sources.
    """
    Reference_SOLIDUS_literature_value = "REFERENCE_VALUE"
    """
    Taken from a reference compilation (e.g., ICRP reference person ventilation values), with the compilation named in provenance_source.
    """


class DoseQuantityEnum(str, Enum):
    """
    Which named dose quantity a value represents - carried from the working group's term table.
    """
    Inhaled_dose = "INHALED_DOSE"
    """
    Amount entering the respiratory tract.
    """
    Deposited_dose = "DEPOSITED_DOSE"
    """
    Amount depositing in a region of the respiratory tract.
    """
    Retained_dose = "RETAINED_DOSE"
    """
    Amount remaining after clearance over a stated time.
    """
    Delivered_dose = "DELIVERED_DOSE"
    """
    Amount reaching the biologically relevant target site (or, in vitro, the cell surface).
    """


class ConcentrationMetricEnum(str, Enum):
    """
    The basis of a reported aerosol concentration (GD 39 section 6.2).
    """
    Mass_basis = "MASS"
    """
    e.g. ug/m3
    """
    Number_basis = "NUMBER"
    """
    e.g. particles/cm3
    """
    Surface_area_basis = "SURFACE_AREA"
    """
    e.g. um2/cm3
    """


class ConcentrationMeasurementMethodEnum(str, Enum):
    """
    How the reported exposure concentration was determined.
    """
    Nominal = "NOMINAL"
    """
    Mass of material fed in divided by airflow; not measured.
    """
    Analytical___gravimetric = "ANALYTICAL_GRAVIMETRIC"
    """
    Filter weighing per sample (TG 412 standard practice).
    """
    Analytical___other = "ANALYTICAL_OTHER"
    """
    Other direct measurement (photometric, chemical analysis), named in evidence or description.
    """


class ExposureConfigurationEnum(str, Enum):
    """
    How the subject met the test atmosphere.
    """
    Whole_body = "WHOLE_BODY"
    Nose_only = "NOSE_ONLY"
    Head_only = "HEAD_ONLY"
    Other = "OTHER"
    """
    e.g. intratracheal instillation, in vitro air-liquid interface delivery.
    """



class EvidenceItem(ConfiguredBaseModel):
    """
    One piece of evidence for a claim: which publication it comes from, an exact quote from that publication, whether the quote supports or refutes the claim, and what kind of study produced it.
    It also records where in the paper the supporting data sits: article_section says which section the quote was taken from (a dose quoted from Methods storage boilerplate is much weaker provenance than one quoted from Results), and figure_reference names the figure or table that reports the underlying data, so a reviewer can find values the extraction could not read out of a chart or image.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/EHS-Data-Standards/evidence'})

    reference: Optional[str] = Field(default=None, description="""The cited publication's PubMed ID, e.g. \"PMID:12345678\".""", json_schema_extra = { "linkml_meta": {'domain_of': ['EvidenceItem', 'PublicationReference'],
         'implements': ['linkml:authoritative_reference']} })
    reference_title: Optional[str] = Field(default=None, description="""The title of the cited publication, copied from the cached reference record (references_cache/), never typed from memory.""", json_schema_extra = { "linkml_meta": {'domain_of': ['EvidenceItem', 'PublicationReference'],
         'implements': ['dcterms:title'],
         'recommended': True} })
    supports: Optional[EvidenceItemSupportEnum] = Field(default=None, description="""Which way the quoted evidence points: does it support the claim, contradict it, or turn out not to bear on it at all.""", json_schema_extra = { "linkml_meta": {'domain_of': ['EvidenceItem']} })
    evidence_source: Optional[EvidenceSourceEnum] = Field(default=None, description="""What kind of study the cited publication reports — classify the paper, not the person doing the extraction.""", json_schema_extra = { "linkml_meta": {'domain_of': ['EvidenceItem']} })
    snippet: Optional[str] = Field(default=None, description="""An exact quote from the cited publication that supports or refutes the claim. Checked automatically: the text must appear word-for-word in the cached copy of the publication.""", json_schema_extra = { "linkml_meta": {'domain_of': ['EvidenceItem'], 'implements': ['linkml:excerpt']} })
    explanation: Optional[str] = Field(default=None, description="""One or two sentences on how the quoted passage supports the specific claim it is attached to.""", json_schema_extra = { "linkml_meta": {'domain_of': ['EvidenceItem']} })
    article_section: Optional[ArticleSectionEnum] = Field(default=None, description="""The section of the publication the quoted passage comes from (abstract, methods, results, a figure caption, a table, ...). Recording the section makes provenance reviewable: a dose or response value quoted from Results carries more weight than one quoted from a Methods sentence about how a compound was stored.""", json_schema_extra = { "linkml_meta": {'domain_of': ['EvidenceItem']} })
    figure_reference: Optional[str] = Field(default=None, description="""The figure or table in the publication that reports the data behind this claim, written the way the paper labels it, e.g. \"Figure 10\", \"Figure 3B\", \"Table 2\". Use this whenever the quantitative result lives in a figure or chart — even when no exact value could be read from it — so a reviewer knows exactly where to look.""", json_schema_extra = { "linkml_meta": {'domain_of': ['EvidenceItem']} })

    @field_validator('reference')
    def pattern_reference(cls, v):
        pattern=re.compile(r"^PMID:\d+$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.search(element):
                    err_msg = f"Invalid reference format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.search(v):
            err_msg = f"Invalid reference format: {v}"
            raise ValueError(err_msg)
        return v


class PublicationReference(ConfiguredBaseModel):
    """
    The publication a data file was extracted from. Every Container names its source paper here, so each kb/ file is traceable to one publication.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/EHS-Data-Standards/evidence'})

    reference: Optional[str] = Field(default=None, description="""The cited publication's PubMed ID, e.g. \"PMID:12345678\".""", json_schema_extra = { "linkml_meta": {'domain_of': ['EvidenceItem', 'PublicationReference'],
         'implements': ['linkml:authoritative_reference']} })
    reference_title: Optional[str] = Field(default=None, description="""The title of the cited publication, copied from the cached reference record (references_cache/), never typed from memory.""", json_schema_extra = { "linkml_meta": {'domain_of': ['EvidenceItem', 'PublicationReference'],
         'implements': ['dcterms:title'],
         'recommended': True} })
    doi: Optional[str] = Field(default=None, description="""The publication's DOI, e.g. \"10.1164/rccm.202001-0086OC\" (without a \"DOI:\" prefix).""", json_schema_extra = { "linkml_meta": {'domain_of': ['PublicationReference']} })

    @field_validator('reference')
    def pattern_reference(cls, v):
        pattern=re.compile(r"^PMID:\d+$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.search(element):
                    err_msg = f"Invalid reference format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.search(v):
            err_msg = f"Invalid reference format: {v}"
            raise ValueError(err_msg)
        return v


class NamedThing(ConfiguredBaseModel):
    """
    A generic entity with an identifier, name, and optional description. The single root class for everything named in the schema: first-class records (assays, study subjects, protocols, key events) as well as descriptive value objects such as exposure conditions, cell lines, and the *Reference classes that point to external ontology terms.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/EHS-Data-Standards/aop_framework'})

    id: str = Field(default=..., description="""A unique identifier for the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Unit']} })
    name: Optional[str] = Field(default=None, description="""A human-readable name for the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Unit'], 'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A detailed description of the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing'], 'slot_uri': 'schema:description'} })


class KeyEvent(NamedThing):
    """
    A measurable change in biological state that is a step in an Adverse Outcome Pathway. Key Events reflect the measurable and essential biological perturbations that   provide evidence for progression leading to a specific adverse outcome. Key events can be Molecular Initiating Events (MIEs), intermediate Key Events, or Adverse Outcomes at the organism/population level.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'ECTO:1000000',
         'from_schema': 'https://w3id.org/EHS-Data-Standards/aop_framework'})

    biological_process: Optional[str] = Field(default=None, description="""The biological process affected by this key event. Should reference a GO biological process term.""", json_schema_extra = { "linkml_meta": {'domain_of': ['KeyEvent']} })
    biological_object: Optional[str] = Field(default=None, description="""The biological entity affected (protein, cell, tissue, organ).""", json_schema_extra = { "linkml_meta": {'domain_of': ['KeyEvent']} })
    biological_action: Optional[BiologicalActionEnum] = Field(default=None, description="""The type of change (increased, decreased, altered, impaired).""", json_schema_extra = { "linkml_meta": {'domain_of': ['KeyEvent']} })
    level_of_biological_organization: Optional[BiologicalOrganizationLevelEnum] = Field(default=None, description="""The level of biological organization at which this key event occurs.""", json_schema_extra = { "linkml_meta": {'domain_of': ['KeyEvent']} })
    occurs_in_cell_type: Optional[str] = Field(default=None, description="""The cell type in which this key event occurs. Should reference a Cell Ontology (CL) term.""", json_schema_extra = { "linkml_meta": {'domain_of': ['KeyEvent']} })
    occurs_in_anatomy: Optional[str] = Field(default=None, description="""The anatomical location where this key event occurs. Should reference a UBERON anatomy term.""", json_schema_extra = { "linkml_meta": {'domain_of': ['KeyEvent']} })
    aopwiki_id: Optional[str] = Field(default=None, description="""The AOP-Wiki identifier for this entity (e.g., \"AOP:411\" for an AOP, \"KE:1234\" for a key event).""", json_schema_extra = { "linkml_meta": {'domain_of': ['KeyEvent', 'AdverseOutcomePathway']} })
    upstream_key_events: Optional[list[KeyEvent]] = Field(default=None, description="""Key events that lead to this key event (upstream in the pathway).""", json_schema_extra = { "linkml_meta": {'domain_of': ['KeyEvent']} })
    downstream_key_events: Optional[list[KeyEvent]] = Field(default=None, description="""Key events that follow this key event (downstream in the pathway).""", json_schema_extra = { "linkml_meta": {'domain_of': ['KeyEvent']} })
    evidence: Optional[list[EvidenceItem]] = Field(default=None, description="""Evidence items backing this object's claims. Each one carries an exact quote from a cited publication.""", json_schema_extra = { "linkml_meta": {'domain_of': ['KeyEvent',
                       'KeyEventRelationship',
                       'Assay',
                       'AssayOutputMeasurement',
                       'ModelExecution'],
         'recommended': True} })
    id: str = Field(default=..., description="""A unique identifier for the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Unit']} })
    name: Optional[str] = Field(default=None, description="""A human-readable name for the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Unit'], 'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A detailed description of the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing'], 'slot_uri': 'schema:description'} })

    @field_validator('biological_process')
    def pattern_biological_process(cls, v):
        pattern=re.compile(r"^GO:\d{7}$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.search(element):
                    err_msg = f"Invalid biological_process format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.search(v):
            err_msg = f"Invalid biological_process format: {v}"
            raise ValueError(err_msg)
        return v

    @field_validator('occurs_in_cell_type')
    def pattern_occurs_in_cell_type(cls, v):
        pattern=re.compile(r"^CL:\d{7}$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.search(element):
                    err_msg = f"Invalid occurs_in_cell_type format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.search(v):
            err_msg = f"Invalid occurs_in_cell_type format: {v}"
            raise ValueError(err_msg)
        return v

    @field_validator('occurs_in_anatomy')
    def pattern_occurs_in_anatomy(cls, v):
        pattern=re.compile(r"^UBERON:\d{7}$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.search(element):
                    err_msg = f"Invalid occurs_in_anatomy format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.search(v):
            err_msg = f"Invalid occurs_in_anatomy format: {v}"
            raise ValueError(err_msg)
        return v


class KeyEventRelationship(NamedThing):
    """
    A directional relationship between two key events in an AOP. Represents the causal linkage between an upstream event and a downstream event with supporting evidence.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/EHS-Data-Standards/aop_framework'})

    upstream_event: Optional[KeyEvent] = Field(default=None, description="""The upstream key event in this relationship (cause).""", json_schema_extra = { "linkml_meta": {'domain_of': ['KeyEventRelationship']} })
    downstream_event: Optional[KeyEvent] = Field(default=None, description="""The downstream key event in this relationship (effect).""", json_schema_extra = { "linkml_meta": {'domain_of': ['KeyEventRelationship']} })
    relationship_type: Optional[str] = Field(default=None, description="""The type of causal relationship (directly leads to, indirectly leads to).""", json_schema_extra = { "linkml_meta": {'domain_of': ['KeyEventRelationship']} })
    evidence_support: Optional[EvidenceSupportEnum] = Field(default=None, description="""Level of evidence supporting this key event relationship.""", json_schema_extra = { "linkml_meta": {'domain_of': ['KeyEventRelationship']} })
    quantitative_understanding: Optional[QuantitativeUnderstandingEnum] = Field(default=None, description="""Level of quantitative understanding of the relationship.""", json_schema_extra = { "linkml_meta": {'domain_of': ['KeyEventRelationship']} })
    evidence: Optional[list[EvidenceItem]] = Field(default=None, description="""Evidence items backing this object's claims. Each one carries an exact quote from a cited publication.""", json_schema_extra = { "linkml_meta": {'domain_of': ['KeyEvent',
                       'KeyEventRelationship',
                       'Assay',
                       'AssayOutputMeasurement',
                       'ModelExecution'],
         'recommended': True} })
    id: str = Field(default=..., description="""A unique identifier for the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Unit']} })
    name: Optional[str] = Field(default=None, description="""A human-readable name for the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Unit'], 'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A detailed description of the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing'], 'slot_uri': 'schema:description'} })


class AdverseOutcome(KeyEvent):
    """
    A specialized type of Key Event that represents the apical endpoint of an Adverse Outcome Pathway. The outcome may be defined at the individual or population level, and is relevant to biomedical, clinical, regulatory, or ecological applications. Because an adverse outcome is itself a Key Event, it inherits upstream_key_events: starting from an outcome, the upstream Key Events can be walked to find every assay that informs them (via each assay's informs_on_key_event), answering \"what data is relevant to this outcome?\" without requiring a curated AOP record.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/EHS-Data-Standards/aop_framework'})

    outcome_level: Optional[OutcomeLevelEnum] = Field(default=None, description="""The level at which the adverse outcome manifests (individual, population).""", json_schema_extra = { "linkml_meta": {'domain_of': ['AdverseOutcome']} })
    outcome_term: Optional[str] = Field(default=None, description="""The disease or phenotype this adverse outcome corresponds to, as a MONDO disease term or an HPO phenotype term. Grounding the outcome to an ontology term makes it findable by name across containers: a query can start from the outcome term, walk upstream_key_events, and collect the assays whose informs_on_key_event matches any Key Event in the chain.""", json_schema_extra = { "linkml_meta": {'domain_of': ['AdverseOutcome']} })
    biological_process: Optional[str] = Field(default=None, description="""The biological process affected by this key event. Should reference a GO biological process term.""", json_schema_extra = { "linkml_meta": {'domain_of': ['KeyEvent']} })
    biological_object: Optional[str] = Field(default=None, description="""The biological entity affected (protein, cell, tissue, organ).""", json_schema_extra = { "linkml_meta": {'domain_of': ['KeyEvent']} })
    biological_action: Optional[BiologicalActionEnum] = Field(default=None, description="""The type of change (increased, decreased, altered, impaired).""", json_schema_extra = { "linkml_meta": {'domain_of': ['KeyEvent']} })
    level_of_biological_organization: Optional[BiologicalOrganizationLevelEnum] = Field(default=None, description="""The level of biological organization at which this key event occurs.""", json_schema_extra = { "linkml_meta": {'domain_of': ['KeyEvent']} })
    occurs_in_cell_type: Optional[str] = Field(default=None, description="""The cell type in which this key event occurs. Should reference a Cell Ontology (CL) term.""", json_schema_extra = { "linkml_meta": {'domain_of': ['KeyEvent']} })
    occurs_in_anatomy: Optional[str] = Field(default=None, description="""The anatomical location where this key event occurs. Should reference a UBERON anatomy term.""", json_schema_extra = { "linkml_meta": {'domain_of': ['KeyEvent']} })
    aopwiki_id: Optional[str] = Field(default=None, description="""The AOP-Wiki identifier for this entity (e.g., \"AOP:411\" for an AOP, \"KE:1234\" for a key event).""", json_schema_extra = { "linkml_meta": {'domain_of': ['KeyEvent', 'AdverseOutcomePathway']} })
    upstream_key_events: Optional[list[KeyEvent]] = Field(default=None, description="""Key events that lead to this key event (upstream in the pathway).""", json_schema_extra = { "linkml_meta": {'domain_of': ['KeyEvent']} })
    downstream_key_events: Optional[list[KeyEvent]] = Field(default=None, description="""Key events that follow this key event (downstream in the pathway).""", json_schema_extra = { "linkml_meta": {'domain_of': ['KeyEvent']} })
    evidence: Optional[list[EvidenceItem]] = Field(default=None, description="""Evidence items backing this object's claims. Each one carries an exact quote from a cited publication.""", json_schema_extra = { "linkml_meta": {'domain_of': ['KeyEvent',
                       'KeyEventRelationship',
                       'Assay',
                       'AssayOutputMeasurement',
                       'ModelExecution'],
         'recommended': True} })
    id: str = Field(default=..., description="""A unique identifier for the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Unit']} })
    name: Optional[str] = Field(default=None, description="""A human-readable name for the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Unit'], 'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A detailed description of the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing'], 'slot_uri': 'schema:description'} })

    @field_validator('outcome_term')
    def pattern_outcome_term(cls, v):
        pattern=re.compile(r"^(MONDO:\d{7}|HP:\d{7})$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.search(element):
                    err_msg = f"Invalid outcome_term format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.search(v):
            err_msg = f"Invalid outcome_term format: {v}"
            raise ValueError(err_msg)
        return v

    @field_validator('biological_process')
    def pattern_biological_process(cls, v):
        pattern=re.compile(r"^GO:\d{7}$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.search(element):
                    err_msg = f"Invalid biological_process format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.search(v):
            err_msg = f"Invalid biological_process format: {v}"
            raise ValueError(err_msg)
        return v

    @field_validator('occurs_in_cell_type')
    def pattern_occurs_in_cell_type(cls, v):
        pattern=re.compile(r"^CL:\d{7}$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.search(element):
                    err_msg = f"Invalid occurs_in_cell_type format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.search(v):
            err_msg = f"Invalid occurs_in_cell_type format: {v}"
            raise ValueError(err_msg)
        return v

    @field_validator('occurs_in_anatomy')
    def pattern_occurs_in_anatomy(cls, v):
        pattern=re.compile(r"^UBERON:\d{7}$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.search(element):
                    err_msg = f"Invalid occurs_in_anatomy format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.search(v):
            err_msg = f"Invalid occurs_in_anatomy format: {v}"
            raise ValueError(err_msg)
        return v


class AdverseOutcomePathway(NamedThing):
    """
    A sequence of causally linked events at different levels of biological organization that lead from a molecular initiating event through intermediate key events to an adverse health outcome. AOPs provide a structured framework for organizing mechanistic evidence.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/EHS-Data-Standards/aop_framework'})

    aopwiki_id: Optional[str] = Field(default=None, description="""The AOP-Wiki identifier for this entity (e.g., \"AOP:411\" for an AOP, \"KE:1234\" for a key event).""", json_schema_extra = { "linkml_meta": {'domain_of': ['KeyEvent', 'AdverseOutcomePathway']} })
    molecular_initiating_event: Optional[MolecularInitiatingEvent] = Field(default=None, description="""The molecular initiating event that starts this AOP.""", json_schema_extra = { "linkml_meta": {'domain_of': ['AdverseOutcomePathway']} })
    key_events: Optional[list[KeyEvent]] = Field(default=None, description="""The key events in this AOP (intermediate events between MIE and AO).""", json_schema_extra = { "linkml_meta": {'domain_of': ['AdverseOutcomePathway', 'Container']} })
    key_event_relationships: Optional[list[KeyEventRelationship]] = Field(default=None, description="""The key event relationships connecting events in this AOP.""", json_schema_extra = { "linkml_meta": {'domain_of': ['AdverseOutcomePathway', 'Container']} })
    adverse_outcome: Optional[AdverseOutcome] = Field(default=None, description="""The adverse outcome that is the apical endpoint of this AOP.""", json_schema_extra = { "linkml_meta": {'domain_of': ['AdverseOutcomePathway']} })
    stressors: Optional[list[str]] = Field(default=None, description="""Chemical or physical stressors that can trigger this AOP.""", json_schema_extra = { "linkml_meta": {'domain_of': ['AdverseOutcomePathway']} })
    id: str = Field(default=..., description="""A unique identifier for the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Unit']} })
    name: Optional[str] = Field(default=None, description="""A human-readable name for the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Unit'], 'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A detailed description of the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing'], 'slot_uri': 'schema:description'} })


class MolecularInitiatingEvent(KeyEvent):
    """
    The initial molecular-level perturbation that starts an Adverse Outcome Pathway. The MIE is the direct interaction between a stressor and a biological target (e.g., receptor binding, enzyme inhibition).
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/EHS-Data-Standards/aop_framework'})

    target_molecule: Optional[str] = Field(default=None, description="""The molecular target of the stressor in the MIE (e.g., receptor, enzyme).""", json_schema_extra = { "linkml_meta": {'domain_of': ['MolecularInitiatingEvent']} })
    biological_process: Optional[str] = Field(default=None, description="""The biological process affected by this key event. Should reference a GO biological process term.""", json_schema_extra = { "linkml_meta": {'domain_of': ['KeyEvent']} })
    biological_object: Optional[str] = Field(default=None, description="""The biological entity affected (protein, cell, tissue, organ).""", json_schema_extra = { "linkml_meta": {'domain_of': ['KeyEvent']} })
    biological_action: Optional[BiologicalActionEnum] = Field(default=None, description="""The type of change (increased, decreased, altered, impaired).""", json_schema_extra = { "linkml_meta": {'domain_of': ['KeyEvent']} })
    level_of_biological_organization: Optional[BiologicalOrganizationLevelEnum] = Field(default=None, description="""The level of biological organization at which this key event occurs.""", json_schema_extra = { "linkml_meta": {'domain_of': ['KeyEvent']} })
    occurs_in_cell_type: Optional[str] = Field(default=None, description="""The cell type in which this key event occurs. Should reference a Cell Ontology (CL) term.""", json_schema_extra = { "linkml_meta": {'domain_of': ['KeyEvent']} })
    occurs_in_anatomy: Optional[str] = Field(default=None, description="""The anatomical location where this key event occurs. Should reference a UBERON anatomy term.""", json_schema_extra = { "linkml_meta": {'domain_of': ['KeyEvent']} })
    aopwiki_id: Optional[str] = Field(default=None, description="""The AOP-Wiki identifier for this entity (e.g., \"AOP:411\" for an AOP, \"KE:1234\" for a key event).""", json_schema_extra = { "linkml_meta": {'domain_of': ['KeyEvent', 'AdverseOutcomePathway']} })
    upstream_key_events: Optional[list[KeyEvent]] = Field(default=None, description="""Key events that lead to this key event (upstream in the pathway).""", json_schema_extra = { "linkml_meta": {'domain_of': ['KeyEvent']} })
    downstream_key_events: Optional[list[KeyEvent]] = Field(default=None, description="""Key events that follow this key event (downstream in the pathway).""", json_schema_extra = { "linkml_meta": {'domain_of': ['KeyEvent']} })
    evidence: Optional[list[EvidenceItem]] = Field(default=None, description="""Evidence items backing this object's claims. Each one carries an exact quote from a cited publication.""", json_schema_extra = { "linkml_meta": {'domain_of': ['KeyEvent',
                       'KeyEventRelationship',
                       'Assay',
                       'AssayOutputMeasurement',
                       'ModelExecution'],
         'recommended': True} })
    id: str = Field(default=..., description="""A unique identifier for the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Unit']} })
    name: Optional[str] = Field(default=None, description="""A human-readable name for the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Unit'], 'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A detailed description of the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing'], 'slot_uri': 'schema:description'} })

    @field_validator('biological_process')
    def pattern_biological_process(cls, v):
        pattern=re.compile(r"^GO:\d{7}$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.search(element):
                    err_msg = f"Invalid biological_process format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.search(v):
            err_msg = f"Invalid biological_process format: {v}"
            raise ValueError(err_msg)
        return v

    @field_validator('occurs_in_cell_type')
    def pattern_occurs_in_cell_type(cls, v):
        pattern=re.compile(r"^CL:\d{7}$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.search(element):
                    err_msg = f"Invalid occurs_in_cell_type format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.search(v):
            err_msg = f"Invalid occurs_in_cell_type format: {v}"
            raise ValueError(err_msg)
        return v

    @field_validator('occurs_in_anatomy')
    def pattern_occurs_in_anatomy(cls, v):
        pattern=re.compile(r"^UBERON:\d{7}$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.search(element):
                    err_msg = f"Invalid occurs_in_anatomy format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.search(v):
            err_msg = f"Invalid occurs_in_anatomy format: {v}"
            raise ValueError(err_msg)
        return v


class Assay(NamedThing):
    """
    A planned process with the objective to produce information about biological state relevant to a Key Event in an Adverse Outcome Pathway. Assays are organized by the functional domain they assess (e.g., ciliary function, oxidative stress), and each domain-specific assay class contains named slots for the specific measurements it can produce. Assays inform on key events and contain the measurement data as named slots.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'abstract': True,
         'class_uri': 'OBI:0000070',
         'from_schema': 'https://w3id.org/EHS-Data-Standards/assay_base'})

    informs_on_key_event: Optional[KeyEvent] = Field(default=None, description="""The Key Event that this assay provides evidence for. This establishes the mechanistic connection between the assay measurements and the Adverse Outcome Pathway framework. Multiple assays can inform on the same key event, providing converging evidence.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Assay']} })
    study_subject: Optional[Union[StudySubject,ModelSystem,InVivoSubject,PopulationSubject,CellularSystem]] = Field(default=None, description="""The subject of the study — what the assay is performed on. Can be a ModelSystem (e.g., CellularSystem), an InVivoSubject, or a PopulationSubject. The type of subject determines which context slots are available.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Assay']} })
    has_exposure_condition: Optional[list[ExposureCondition]] = Field(default=None, description="""The exposure condition(s) applied to the study subject. Captures the agent, concentration, duration, and timing of exposure/treatment. Multivalued to support co-exposures or dose-response series.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Assay']} })
    follows_protocols: Optional[list[Union[Protocol,ImagingProtocol,StainingProtocol,SpirometryProtocol,MolecularAssayProtocol]]] = Field(default=None, description="""The Protocol(s) that this assay follows. Any Protocol or Protocol subclass (ImagingProtocol, StainingProtocol, SpirometryProtocol, MolecularAssayProtocol) is valid. Use this for general protocol references; assay subclasses also have typed protocol slots for domain-specific protocols.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Assay']} })
    has_specified_output: Optional[list[AssayOutputMeasurement]] = Field(default=None, description="""The measurement results produced by this assay — the specified output of a planned process (OBI). Contains the domain-specific measurement values (e.g., beat frequency, cilia length for CiliaryFunctionAssay). Multivalued: one output record per experimental condition or group, so a control group and each treatment concentration in a dose-response series each get their own record (marked with experimental_group and linked to the exposure via measured_under).""", json_schema_extra = { "linkml_meta": {'domain_of': ['Assay'], 'exact_mappings': ['OBI:0000299']} })
    assay_date: Optional[date] = Field(default=None, description="""Date when the assay was performed.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Assay']} })
    evidence: Optional[list[EvidenceItem]] = Field(default=None, description="""Evidence items backing this object's claims. Each one carries an exact quote from a cited publication.""", json_schema_extra = { "linkml_meta": {'domain_of': ['KeyEvent',
                       'KeyEventRelationship',
                       'Assay',
                       'AssayOutputMeasurement',
                       'ModelExecution'],
         'recommended': True} })
    id: str = Field(default=..., description="""A unique identifier for the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Unit']} })
    name: Optional[str] = Field(default=None, description="""A human-readable name for the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Unit'], 'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A detailed description of the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing'], 'slot_uri': 'schema:description'} })


class AssayOutputMeasurement(NamedThing):
    """
    The measurement results produced by an assay. The specified output of a planned process. Each domain-specific assay class has a corresponding AssayOutputMeasurement subclass containing the named measurement slots for that assay type. This class represents the \"output\" in the Input/Process/Output model: what was measured and what values were obtained.
    One AssayOutputMeasurement record represents the results for ONE experimental condition or group. When a study reports a control group and one or more treated groups (or a dose-response series), each group gets its own output record, marked with experimental_group and linked to the specific exposure condition via measured_under.
    When a paper reports a result only as a chart or image (a bar graph, a stained section) and no exact number appears in the text, still create the output record: set data_in_figure_only, leave the numeric measurement slots empty, and attach an evidence item whose figure_reference names the figure, so the endpoint and its location are captured even though the value is not.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'abstract': True,
         'exact_mappings': ['IAO:0000109'],
         'from_schema': 'https://w3id.org/EHS-Data-Standards/assay_base'})

    evidence: Optional[list[EvidenceItem]] = Field(default=None, description="""Evidence items backing this object's claims. Each one carries an exact quote from a cited publication.""", json_schema_extra = { "linkml_meta": {'domain_of': ['KeyEvent',
                       'KeyEventRelationship',
                       'Assay',
                       'AssayOutputMeasurement',
                       'ModelExecution'],
         'recommended': True} })
    experimental_group: Optional[ExperimentalGroupEnum] = Field(default=None, description="""The role of this output record's group in the experimental design: control, vehicle control, baseline, treated, recovery, or sham. Lets extraction distinguish the control/baseline response from the treated response so a change relative to control can be assembled downstream.""", json_schema_extra = { "linkml_meta": {'domain_of': ['AssayOutputMeasurement']} })
    measured_under: Optional[str] = Field(default=None, description="""Reference (by id) to the specific ExposureCondition this output record was measured under. Links each set of response values to the concentration/treatment it corresponds to, so a dose-response series keeps each response paired with its exposure level. The referenced condition should be listed in the assay's has_exposure_condition.""", json_schema_extra = { "linkml_meta": {'domain_of': ['AssayOutputMeasurement']} })
    data_in_figure_only: Optional[bool] = Field(default=None, description="""True when the quantitative values for this output record are reported only in a figure or chart and could not be read from the text. The record then documents that the endpoint was measured and where its data lives (via an evidence item's figure_reference and article_section), without numeric values. This keeps figure-only results visible to reviewers in the workbook instead of silently dropping them.""", json_schema_extra = { "linkml_meta": {'domain_of': ['AssayOutputMeasurement']} })
    id: str = Field(default=..., description="""A unique identifier for the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Unit']} })
    name: Optional[str] = Field(default=None, description="""A human-readable name for the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Unit'], 'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A detailed description of the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing'], 'slot_uri': 'schema:description'} })


class StudySubject(NamedThing):
    """
    The subject of a study — what the assay is performed on. Subclasses capture different experimental contexts (model systems, living subjects, populations) with context-appropriate slots. The type of subject determines which slots are available, replacing the old mixin pattern.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/EHS-Data-Standards/assay_base'})

    subject_type: Literal["StudySubject"] = Field(default="StudySubject", description="""The specific type of study subject. Used to designate which concrete class (e.g., CellularSystem, InVivoSubject) is instantiated for polymorphic study_subject slots.""", json_schema_extra = { "linkml_meta": {'designates_type': True, 'domain_of': ['StudySubject']} })
    species: Optional[SpeciesReference] = Field(default=None, description="""The species of origin for the cells, organism, or population being studied. Reference to NCBITaxon term. Applies to any study subject: a human cohort records Homo sapiens here just as a cell line records its species of origin.""", json_schema_extra = { "linkml_meta": {'aliases': ['model_species'],
         'bindings': [{'binds_value_of': 'id',
                       'obligation_level': 'REQUIRED',
                       'range': 'SpeciesTerm'}],
         'domain_of': ['StudySubject', 'CellLine']} })
    id: str = Field(default=..., description="""A unique identifier for the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Unit']} })
    name: Optional[str] = Field(default=None, description="""A human-readable name for the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Unit'], 'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A detailed description of the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing'], 'slot_uri': 'schema:description'} })


class ModelSystem(StudySubject):
    """
    An in vitro or ex vivo model system used to study biological processes. Parent class for cell-based and other model systems.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/EHS-Data-Standards/assay_base'})

    subject_type: Literal["ModelSystem"] = Field(default="ModelSystem", description="""The specific type of study subject. Used to designate which concrete class (e.g., CellularSystem, InVivoSubject) is instantiated for polymorphic study_subject slots.""", json_schema_extra = { "linkml_meta": {'designates_type': True, 'domain_of': ['StudySubject']} })
    species: Optional[SpeciesReference] = Field(default=None, description="""The species of origin for the cells, organism, or population being studied. Reference to NCBITaxon term. Applies to any study subject: a human cohort records Homo sapiens here just as a cell line records its species of origin.""", json_schema_extra = { "linkml_meta": {'aliases': ['model_species'],
         'bindings': [{'binds_value_of': 'id',
                       'obligation_level': 'REQUIRED',
                       'range': 'SpeciesTerm'}],
         'domain_of': ['StudySubject', 'CellLine']} })
    id: str = Field(default=..., description="""A unique identifier for the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Unit']} })
    name: Optional[str] = Field(default=None, description="""A human-readable name for the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Unit'], 'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A detailed description of the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing'], 'slot_uri': 'schema:description'} })


class InVivoSubject(StudySubject):
    """
    A living human or animal subject from whom measurements are taken. Used for clinical assays (lung function, BALF/sputum) and any assay performed on living subjects.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/EHS-Data-Standards/assay_base'})

    age: Optional[QuantityValue] = Field(default=None, description="""Age of the subject.""", json_schema_extra = { "linkml_meta": {'domain_of': ['InVivoSubject']} })
    sex: Optional[str] = Field(default=None, description="""Biological sex of the subject.""", json_schema_extra = { "linkml_meta": {'domain_of': ['InVivoSubject']} })
    subject_characteristics: Optional[str] = Field(default=None, description="""Relevant subject characteristics (disease state, medications, etc.). TIER 1 for LungFunctionAssay per user feedback.""", json_schema_extra = { "linkml_meta": {'domain_of': ['InVivoSubject']} })
    disease_state: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['InVivoSubject', 'CellLine']} })
    sample_type: Optional[SampleTypeEnum] = Field(default=None, description="""Type of biological sample (e.g., sputum, BALF, blood).""", json_schema_extra = { "linkml_meta": {'domain_of': ['InVivoSubject']} })
    collection_site: Optional[str] = Field(default=None, description="""Anatomical site of sample collection.""", json_schema_extra = { "linkml_meta": {'domain_of': ['InVivoSubject']} })
    collection_date: Optional[date] = Field(default=None, description="""Date when the sample was collected.""", json_schema_extra = { "linkml_meta": {'domain_of': ['InVivoSubject']} })
    sample_collection_method: Optional[str] = Field(default=None, description="""Method used for sample collection in vivo (e.g., bronchoscopy, induced sputum, spirometry).""", json_schema_extra = { "linkml_meta": {'domain_of': ['InVivoSubject']} })
    clinical_context: Optional[str] = Field(default=None, description="""Clinical context for in vivo measurements (e.g., routine screening, post-exposure assessment, disease monitoring, baseline spirometry).""", json_schema_extra = { "linkml_meta": {'domain_of': ['InVivoSubject']} })
    member_of_cohort: Optional[str] = Field(default=None, description="""The cohort this subject record belongs to. Use when one study cohort is sampled in multiple ways: give each sampling context its own InVivoSubject with its specimen slots, and point them all to one PopulationSubject holding cohort_size and shared characteristics.""", json_schema_extra = { "linkml_meta": {'domain_of': ['InVivoSubject']} })
    subject_type: Literal["InVivoSubject"] = Field(default="InVivoSubject", description="""The specific type of study subject. Used to designate which concrete class (e.g., CellularSystem, InVivoSubject) is instantiated for polymorphic study_subject slots.""", json_schema_extra = { "linkml_meta": {'designates_type': True, 'domain_of': ['StudySubject']} })
    species: Optional[SpeciesReference] = Field(default=None, description="""The species of origin for the cells, organism, or population being studied. Reference to NCBITaxon term. Applies to any study subject: a human cohort records Homo sapiens here just as a cell line records its species of origin.""", json_schema_extra = { "linkml_meta": {'aliases': ['model_species'],
         'bindings': [{'binds_value_of': 'id',
                       'obligation_level': 'REQUIRED',
                       'range': 'SpeciesTerm'}],
         'domain_of': ['StudySubject', 'CellLine']} })
    id: str = Field(default=..., description="""A unique identifier for the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Unit']} })
    name: Optional[str] = Field(default=None, description="""A human-readable name for the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Unit'], 'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A detailed description of the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing'], 'slot_uri': 'schema:description'} })


class PopulationSubject(StudySubject):
    """
    A population or cohort of subjects studied in aggregate. Used for epidemiological or population-level analyses. Can optionally hold references to individual InVivoSubject members.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/EHS-Data-Standards/assay_base'})

    cohort_size: Optional[int] = Field(default=None, description="""Number of subjects in the cohort or population.""", json_schema_extra = { "linkml_meta": {'domain_of': ['PopulationSubject']} })
    inclusion_criteria: Optional[str] = Field(default=None, description="""Criteria for inclusion in the study population.""", json_schema_extra = { "linkml_meta": {'domain_of': ['PopulationSubject']} })
    age_range: Optional[QuantityRange] = Field(default=None, description="""Age range of the study population.""", json_schema_extra = { "linkml_meta": {'domain_of': ['PopulationSubject']} })
    subjects: Optional[list[InVivoSubject]] = Field(default=None, description="""Individual subjects in the population or cohort. Optional — use when individual-level data is available alongside aggregate cohort metadata.""", json_schema_extra = { "linkml_meta": {'domain_of': ['PopulationSubject']} })
    subject_type: Literal["PopulationSubject"] = Field(default="PopulationSubject", description="""The specific type of study subject. Used to designate which concrete class (e.g., CellularSystem, InVivoSubject) is instantiated for polymorphic study_subject slots.""", json_schema_extra = { "linkml_meta": {'designates_type': True, 'domain_of': ['StudySubject']} })
    species: Optional[SpeciesReference] = Field(default=None, description="""The species of origin for the cells, organism, or population being studied. Reference to NCBITaxon term. Applies to any study subject: a human cohort records Homo sapiens here just as a cell line records its species of origin.""", json_schema_extra = { "linkml_meta": {'aliases': ['model_species'],
         'bindings': [{'binds_value_of': 'id',
                       'obligation_level': 'REQUIRED',
                       'range': 'SpeciesTerm'}],
         'domain_of': ['StudySubject', 'CellLine']} })
    id: str = Field(default=..., description="""A unique identifier for the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Unit']} })
    name: Optional[str] = Field(default=None, description="""A human-readable name for the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Unit'], 'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A detailed description of the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing'], 'slot_uri': 'schema:description'} })


class Protocol(NamedThing):
    """
    A detailed set of steps for how to perform a specific assay. Protocols ensure reproducibility across laboratories. Contains universal slots; domain-specific details are in protocol subclasses (ImagingProtocol, StainingProtocol, etc.). Protocols can reference other protocols via sub_protocols to represent composite workflows (e.g., sample preparation, wash steps, or post-processing protocols that are shared across assays).
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'OBI:0000272',
         'from_schema': 'https://w3id.org/EHS-Data-Standards/assay_base'})

    protocol_type: Literal["Protocol"] = Field(default="Protocol", description="""The specific type of protocol. Used to designate which concrete class (e.g., ImagingProtocol, StainingProtocol, SpirometryProtocol, MolecularAssayProtocol) is instantiated for polymorphic protocol slots.""", json_schema_extra = { "linkml_meta": {'designates_type': True, 'domain_of': ['Protocol']} })
    protocol_version: Optional[str] = Field(default=None, description="""Version of the protocol.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Protocol']} })
    equipment_required: Optional[list[str]] = Field(default=None, description="""Equipment required for this protocol.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Protocol']} })
    sub_protocols: Optional[list[Union[Protocol,ImagingProtocol,StainingProtocol,SpirometryProtocol,MolecularAssayProtocol]]] = Field(default=None, description="""Other protocols that are part of this protocol's workflow. Use this to compose protocols from reusable steps (e.g., sample preparation, wash steps, fixation, post-processing). Any Protocol or Protocol subclass is valid.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Protocol']} })
    quality_control_criteria: Optional[str] = Field(default=None, description="""Quality control acceptance criteria.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Protocol']} })
    replicate_requirements: Optional[int] = Field(default=None, description="""Number of replicates required.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Protocol']} })
    protocol_author: Optional[str] = Field(default=None, description="""Author of the protocol.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Protocol']} })
    institution: Optional[str] = Field(default=None, description="""Institution where protocol was developed.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Protocol']} })
    publication_reference: Optional[str] = Field(default=None, description="""Reference to protocol publication.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Protocol']} })
    last_updated: Optional[date] = Field(default=None, description="""Date protocol was last updated.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Protocol']} })
    validation_status: Optional[str] = Field(default=None, description="""Validation status of the protocol.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Protocol']} })
    id: str = Field(default=..., description="""A unique identifier for the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Unit']} })
    name: Optional[str] = Field(default=None, description="""A human-readable name for the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Unit'], 'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A detailed description of the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing'], 'slot_uri': 'schema:description'} })


class ImagingProtocol(Protocol):
    """
    Protocol for imaging-based assays (CBF, ASL, MCC). Captures frame rate, duration, resolution, and tracer/labeling details.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/EHS-Data-Standards/assay_base'})

    imaging_frame_rate: Optional[QuantityValue] = Field(default=None, description="""Frame rate for video/imaging acquisition (e.g., 200 fps).""", json_schema_extra = { "linkml_meta": {'domain_of': ['ImagingProtocol']} })
    imaging_duration: Optional[QuantityValue] = Field(default=None, description="""Duration of imaging session.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ImagingProtocol']} })
    spatial_resolution: Optional[QuantityValue] = Field(default=None, description="""Spatial resolution of imaging (e.g., 1-2 um axial resolution).""", json_schema_extra = { "linkml_meta": {'domain_of': ['ImagingProtocol']} })
    fluorescent_labeling: Optional[str] = Field(default=None, description="""Fluorescent label or tracer used.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ImagingProtocol']} })
    fluorescent_tracer: Optional[str] = Field(default=None, description="""Fluorescent tracer used for tracking (MCC assays).""", json_schema_extra = { "linkml_meta": {'domain_of': ['ImagingProtocol']} })
    evaporation_prevention: Optional[str] = Field(default=None, description="""Method used to prevent evaporation (e.g., perfluorocarbon overlay).""", json_schema_extra = { "linkml_meta": {'domain_of': ['ImagingProtocol']} })
    particle_tracking_method: Optional[str] = Field(default=None, description="""Method used for tracking particles or mucus.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ImagingProtocol']} })
    temperature_control: Optional[QuantityValue] = Field(default=None, description="""Temperature conditions during the procedure (e.g., 37C).""", json_schema_extra = { "linkml_meta": {'domain_of': ['ImagingProtocol']} })
    humidity_control: Optional[QuantityValue] = Field(default=None, description="""Humidity conditions during the procedure.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ImagingProtocol']} })
    particle_size: Optional[QuantityValue] = Field(default=None, description="""Size of tracking particles.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ImagingProtocol']} })
    protocol_type: Literal["ImagingProtocol"] = Field(default="ImagingProtocol", description="""The specific type of protocol. Used to designate which concrete class (e.g., ImagingProtocol, StainingProtocol, SpirometryProtocol, MolecularAssayProtocol) is instantiated for polymorphic protocol slots.""", json_schema_extra = { "linkml_meta": {'designates_type': True, 'domain_of': ['Protocol']} })
    protocol_version: Optional[str] = Field(default=None, description="""Version of the protocol.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Protocol']} })
    equipment_required: Optional[list[str]] = Field(default=None, description="""Equipment required for this protocol.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Protocol']} })
    sub_protocols: Optional[list[Union[Protocol,ImagingProtocol,StainingProtocol,SpirometryProtocol,MolecularAssayProtocol]]] = Field(default=None, description="""Other protocols that are part of this protocol's workflow. Use this to compose protocols from reusable steps (e.g., sample preparation, wash steps, fixation, post-processing). Any Protocol or Protocol subclass is valid.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Protocol']} })
    quality_control_criteria: Optional[str] = Field(default=None, description="""Quality control acceptance criteria.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Protocol']} })
    replicate_requirements: Optional[int] = Field(default=None, description="""Number of replicates required.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Protocol']} })
    protocol_author: Optional[str] = Field(default=None, description="""Author of the protocol.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Protocol']} })
    institution: Optional[str] = Field(default=None, description="""Institution where protocol was developed.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Protocol']} })
    publication_reference: Optional[str] = Field(default=None, description="""Reference to protocol publication.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Protocol']} })
    last_updated: Optional[date] = Field(default=None, description="""Date protocol was last updated.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Protocol']} })
    validation_status: Optional[str] = Field(default=None, description="""Validation status of the protocol.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Protocol']} })
    id: str = Field(default=..., description="""A unique identifier for the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Unit']} })
    name: Optional[str] = Field(default=None, description="""A human-readable name for the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Unit'], 'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A detailed description of the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing'], 'slot_uri': 'schema:description'} })


class StainingProtocol(Protocol):
    """
    Protocol for staining-based assays (goblet cell, immunofluorescence). Captures staining type, antibodies, fixation, and detection details.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/EHS-Data-Standards/assay_base'})

    staining_type: Optional[str] = Field(default=None, description="""Type of staining used (e.g., immunofluorescence, AB-PAS).""", json_schema_extra = { "linkml_meta": {'domain_of': ['StainingProtocol']} })
    antibodies_used: Optional[list[str]] = Field(default=None, description="""Antibodies used in staining or detection.""", json_schema_extra = { "linkml_meta": {'domain_of': ['StainingProtocol', 'MolecularAssayProtocol']} })
    detection_method: Optional[str] = Field(default=None, description="""Detection method used (e.g., flow cytometry, plate reader).""", json_schema_extra = { "linkml_meta": {'domain_of': ['StainingProtocol', 'MolecularAssayProtocol']} })
    normalization_method: Optional[str] = Field(default=None, description="""Method used for data normalization.""", json_schema_extra = { "linkml_meta": {'domain_of': ['StainingProtocol', 'MolecularAssayProtocol']} })
    fixation_method: Optional[str] = Field(default=None, description="""Fixation method used for tissue/cell preparation.""", json_schema_extra = { "linkml_meta": {'domain_of': ['StainingProtocol']} })
    counterstain: Optional[str] = Field(default=None, description="""Counterstain used (e.g., hematoxylin, DAPI).""", json_schema_extra = { "linkml_meta": {'domain_of': ['StainingProtocol']} })
    protocol_type: Literal["StainingProtocol"] = Field(default="StainingProtocol", description="""The specific type of protocol. Used to designate which concrete class (e.g., ImagingProtocol, StainingProtocol, SpirometryProtocol, MolecularAssayProtocol) is instantiated for polymorphic protocol slots.""", json_schema_extra = { "linkml_meta": {'designates_type': True, 'domain_of': ['Protocol']} })
    protocol_version: Optional[str] = Field(default=None, description="""Version of the protocol.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Protocol']} })
    equipment_required: Optional[list[str]] = Field(default=None, description="""Equipment required for this protocol.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Protocol']} })
    sub_protocols: Optional[list[Union[Protocol,ImagingProtocol,StainingProtocol,SpirometryProtocol,MolecularAssayProtocol]]] = Field(default=None, description="""Other protocols that are part of this protocol's workflow. Use this to compose protocols from reusable steps (e.g., sample preparation, wash steps, fixation, post-processing). Any Protocol or Protocol subclass is valid.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Protocol']} })
    quality_control_criteria: Optional[str] = Field(default=None, description="""Quality control acceptance criteria.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Protocol']} })
    replicate_requirements: Optional[int] = Field(default=None, description="""Number of replicates required.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Protocol']} })
    protocol_author: Optional[str] = Field(default=None, description="""Author of the protocol.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Protocol']} })
    institution: Optional[str] = Field(default=None, description="""Institution where protocol was developed.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Protocol']} })
    publication_reference: Optional[str] = Field(default=None, description="""Reference to protocol publication.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Protocol']} })
    last_updated: Optional[date] = Field(default=None, description="""Date protocol was last updated.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Protocol']} })
    validation_status: Optional[str] = Field(default=None, description="""Validation status of the protocol.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Protocol']} })
    id: str = Field(default=..., description="""A unique identifier for the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Unit']} })
    name: Optional[str] = Field(default=None, description="""A human-readable name for the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Unit'], 'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A detailed description of the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing'], 'slot_uri': 'schema:description'} })


class SpirometryProtocol(Protocol):
    """
    Protocol for lung function / spirometry assays. Captures spirometry standards, bronchodilator details, and plethysmography method.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/EHS-Data-Standards/assay_base'})

    spirometry_standard: Optional[str] = Field(default=None, description="""Spirometry standard followed (e.g., ATS/ERS 2019).""", json_schema_extra = { "linkml_meta": {'domain_of': ['SpirometryProtocol']} })
    bronchodilator_agent: Optional[str] = Field(default=None, description="""Bronchodilator agent used (e.g., albuterol).""", json_schema_extra = { "linkml_meta": {'domain_of': ['SpirometryProtocol']} })
    bronchodilator_dose: Optional[QuantityValue] = Field(default=None, description="""Dose of bronchodilator administered.""", json_schema_extra = { "linkml_meta": {'domain_of': ['SpirometryProtocol']} })
    plethysmography_method: Optional[str] = Field(default=None, description="""Method for plethysmography measurement.""", json_schema_extra = { "linkml_meta": {'domain_of': ['SpirometryProtocol']} })
    protocol_type: Literal["SpirometryProtocol"] = Field(default="SpirometryProtocol", description="""The specific type of protocol. Used to designate which concrete class (e.g., ImagingProtocol, StainingProtocol, SpirometryProtocol, MolecularAssayProtocol) is instantiated for polymorphic protocol slots.""", json_schema_extra = { "linkml_meta": {'designates_type': True, 'domain_of': ['Protocol']} })
    protocol_version: Optional[str] = Field(default=None, description="""Version of the protocol.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Protocol']} })
    equipment_required: Optional[list[str]] = Field(default=None, description="""Equipment required for this protocol.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Protocol']} })
    sub_protocols: Optional[list[Union[Protocol,ImagingProtocol,StainingProtocol,SpirometryProtocol,MolecularAssayProtocol]]] = Field(default=None, description="""Other protocols that are part of this protocol's workflow. Use this to compose protocols from reusable steps (e.g., sample preparation, wash steps, fixation, post-processing). Any Protocol or Protocol subclass is valid.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Protocol']} })
    quality_control_criteria: Optional[str] = Field(default=None, description="""Quality control acceptance criteria.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Protocol']} })
    replicate_requirements: Optional[int] = Field(default=None, description="""Number of replicates required.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Protocol']} })
    protocol_author: Optional[str] = Field(default=None, description="""Author of the protocol.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Protocol']} })
    institution: Optional[str] = Field(default=None, description="""Institution where protocol was developed.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Protocol']} })
    publication_reference: Optional[str] = Field(default=None, description="""Reference to protocol publication.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Protocol']} })
    last_updated: Optional[date] = Field(default=None, description="""Date protocol was last updated.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Protocol']} })
    validation_status: Optional[str] = Field(default=None, description="""Validation status of the protocol.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Protocol']} })
    id: str = Field(default=..., description="""A unique identifier for the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Unit']} })
    name: Optional[str] = Field(default=None, description="""A human-readable name for the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Unit'], 'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A detailed description of the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing'], 'slot_uri': 'schema:description'} })


class MolecularAssayProtocol(Protocol):
    """
    Protocol for molecular biology assays (qRT-PCR, Western blot, ELISA). Captures detection method, normalization, primers, and platform details.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/EHS-Data-Standards/assay_base'})

    detection_method: Optional[str] = Field(default=None, description="""Detection method used (e.g., flow cytometry, plate reader).""", json_schema_extra = { "linkml_meta": {'domain_of': ['StainingProtocol', 'MolecularAssayProtocol']} })
    normalization_method: Optional[str] = Field(default=None, description="""Method used for data normalization.""", json_schema_extra = { "linkml_meta": {'domain_of': ['StainingProtocol', 'MolecularAssayProtocol']} })
    antibodies_used: Optional[list[str]] = Field(default=None, description="""Antibodies used in staining or detection.""", json_schema_extra = { "linkml_meta": {'domain_of': ['StainingProtocol', 'MolecularAssayProtocol']} })
    primer_sequences: Optional[list[str]] = Field(default=None, description="""Primer sequences used for PCR-based methods.""", json_schema_extra = { "linkml_meta": {'domain_of': ['MolecularAssayProtocol']} })
    reference_gene: Optional[str] = Field(default=None, description="""Reference/housekeeping gene used for normalization.""", json_schema_extra = { "linkml_meta": {'domain_of': ['MolecularAssayProtocol']} })
    lysis_buffer: Optional[str] = Field(default=None, description="""Lysis buffer used for sample preparation.""", json_schema_extra = { "linkml_meta": {'domain_of': ['MolecularAssayProtocol']} })
    platform: Optional[str] = Field(default=None, description="""Assay platform or instrument used (e.g., QuantStudio, Illumina).""", json_schema_extra = { "linkml_meta": {'domain_of': ['MolecularAssayProtocol']} })
    protocol_type: Literal["MolecularAssayProtocol"] = Field(default="MolecularAssayProtocol", description="""The specific type of protocol. Used to designate which concrete class (e.g., ImagingProtocol, StainingProtocol, SpirometryProtocol, MolecularAssayProtocol) is instantiated for polymorphic protocol slots.""", json_schema_extra = { "linkml_meta": {'designates_type': True, 'domain_of': ['Protocol']} })
    protocol_version: Optional[str] = Field(default=None, description="""Version of the protocol.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Protocol']} })
    equipment_required: Optional[list[str]] = Field(default=None, description="""Equipment required for this protocol.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Protocol']} })
    sub_protocols: Optional[list[Union[Protocol,ImagingProtocol,StainingProtocol,SpirometryProtocol,MolecularAssayProtocol]]] = Field(default=None, description="""Other protocols that are part of this protocol's workflow. Use this to compose protocols from reusable steps (e.g., sample preparation, wash steps, fixation, post-processing). Any Protocol or Protocol subclass is valid.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Protocol']} })
    quality_control_criteria: Optional[str] = Field(default=None, description="""Quality control acceptance criteria.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Protocol']} })
    replicate_requirements: Optional[int] = Field(default=None, description="""Number of replicates required.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Protocol']} })
    protocol_author: Optional[str] = Field(default=None, description="""Author of the protocol.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Protocol']} })
    institution: Optional[str] = Field(default=None, description="""Institution where protocol was developed.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Protocol']} })
    publication_reference: Optional[str] = Field(default=None, description="""Reference to protocol publication.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Protocol']} })
    last_updated: Optional[date] = Field(default=None, description="""Date protocol was last updated.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Protocol']} })
    validation_status: Optional[str] = Field(default=None, description="""Validation status of the protocol.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Protocol']} })
    id: str = Field(default=..., description="""A unique identifier for the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Unit']} })
    name: Optional[str] = Field(default=None, description="""A human-readable name for the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Unit'], 'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A detailed description of the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing'], 'slot_uri': 'schema:description'} })


class QuantityValue(ConfiguredBaseModel):
    """
    A quantity with a numeric value and unit of measurement. Used for all measurement values in assays. Optionally records what kind of central value this is (mean, median, single measurement), the reported variability around it (SD, SEM, confidence interval, range), and the number of subjects or replicates behind it. Keeping variability separate from the central value lets downstream analyses use each independently.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/EHS-Data-Standards/assay_base'})

    value: Optional[str] = Field(default=None, description="""The numeric value of the quantity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['QuantityValue', 'Variability']} })
    unit: Optional[Unit] = Field(default=None, description="""The unit of measurement.""", json_schema_extra = { "linkml_meta": {'bindings': [{'binds_value_of': 'id',
                       'obligation_level': 'REQUIRED',
                       'range': 'UnitTerm'}],
         'domain_of': ['QuantityValue', 'Variability', 'QuantityRange']} })
    central_tendency: Optional[CentralTendencyEnum] = Field(default=None, description="""What kind of central value the reported number is: a mean, median, geometric mean, or a single measurement. Important for combining results across studies.""", json_schema_extra = { "linkml_meta": {'domain_of': ['QuantityValue']} })
    variability: Optional[Variability] = Field(default=None, description="""The reported variability around the value (SD, SEM, confidence interval, or range), kept separate from the central value itself.""", json_schema_extra = { "linkml_meta": {'domain_of': ['QuantityValue']} })
    sample_size: Optional[int] = Field(default=None, description="""Number of subjects, samples, or replicates behind this value.""", json_schema_extra = { "linkml_meta": {'domain_of': ['QuantityValue']} })


class Variability(ConfiguredBaseModel):
    """
    The reported spread or uncertainty around a measured value, kept separate from the value itself because papers report it in different forms. Use variability_type to say what was reported (standard deviation, standard error, confidence interval, range) and either a single magnitude (value) or bounds (lower_bound/upper_bound), with a unit when it differs from the measurement's unit.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/EHS-Data-Standards/assay_base'})

    variability_type: Optional[VariabilityTypeEnum] = Field(default=None, description="""The kind of variability reported (standard deviation, standard error, 95% confidence interval, range, interquartile range).""", json_schema_extra = { "linkml_meta": {'domain_of': ['Variability']} })
    value: Optional[str] = Field(default=None, description="""The numeric value of the quantity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['QuantityValue', 'Variability']} })
    lower_bound: Optional[str] = Field(default=None, description="""Lower bound when variability is reported as an interval (confidence interval, range, IQR).""", json_schema_extra = { "linkml_meta": {'domain_of': ['Variability']} })
    upper_bound: Optional[str] = Field(default=None, description="""Upper bound when variability is reported as an interval (confidence interval, range, IQR).""", json_schema_extra = { "linkml_meta": {'domain_of': ['Variability']} })
    unit: Optional[Unit] = Field(default=None, description="""The unit of measurement.""", json_schema_extra = { "linkml_meta": {'bindings': [{'binds_value_of': 'id',
                       'obligation_level': 'REQUIRED',
                       'range': 'UnitTerm'}],
         'domain_of': ['QuantityValue', 'Variability', 'QuantityRange']} })


class Unit(ConfiguredBaseModel):
    """
    A unit of measurement from a standard ontology (UO, UCUM, QUDT, STATO).
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/EHS-Data-Standards/assay_base',
         'id_prefixes': ['UO', 'UCUM', 'QUDT', 'STATO'],
         'slot_usage': {'id': {'name': 'id',
                               'pattern': '^(UO:\\d{7}|UCUM:\\S+|QUDT:\\S+|STATO:\\d{7})$'}}})

    id: str = Field(default=..., description="""A unique identifier for the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Unit']} })
    name: Optional[str] = Field(default=None, description="""A human-readable name for the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Unit'], 'slot_uri': 'schema:name'} })

    @field_validator('id')
    def pattern_id(cls, v):
        pattern=re.compile(r"^(UO:\d{7}|UCUM:\S+|QUDT:\S+|STATO:\d{7})$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.search(element):
                    err_msg = f"Invalid id format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.search(v):
            err_msg = f"Invalid id format: {v}"
            raise ValueError(err_msg)
        return v


class CellTypeReference(NamedThing):
    """
    A reference to a cell type from the Cell Ontology (CL).
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/EHS-Data-Standards/assay_base',
         'id_prefixes': ['CL'],
         'slot_usage': {'id': {'name': 'id', 'pattern': '^CL:\\d{7}$'}}})

    id: str = Field(default=..., description="""A unique identifier for the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Unit']} })
    name: Optional[str] = Field(default=None, description="""A human-readable name for the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Unit'], 'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A detailed description of the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing'], 'slot_uri': 'schema:description'} })

    @field_validator('id')
    def pattern_id(cls, v):
        pattern=re.compile(r"^CL:\d{7}$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.search(element):
                    err_msg = f"Invalid id format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.search(v):
            err_msg = f"Invalid id format: {v}"
            raise ValueError(err_msg)
        return v


class SpeciesReference(NamedThing):
    """
    A reference to a species from the NCBI Taxonomy. This is a term holder, not a kind of study subject: it is the value of the species slot on a StudySubject or CellLine (e.g., a human cohort carries species = NCBITaxon:9606 Homo sapiens), the same way CellTypeReference holds a Cell Ontology term for cell_type.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/EHS-Data-Standards/assay_base',
         'id_prefixes': ['NCBITaxon'],
         'slot_usage': {'id': {'name': 'id', 'pattern': '^NCBITaxon:\\d+$'}}})

    id: str = Field(default=..., description="""A unique identifier for the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Unit']} })
    name: Optional[str] = Field(default=None, description="""A human-readable name for the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Unit'], 'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A detailed description of the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing'], 'slot_uri': 'schema:description'} })

    @field_validator('id')
    def pattern_id(cls, v):
        pattern=re.compile(r"^NCBITaxon:\d+$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.search(element):
                    err_msg = f"Invalid id format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.search(v):
            err_msg = f"Invalid id format: {v}"
            raise ValueError(err_msg)
        return v


class ChemicalEntityReference(NamedThing):
    """
    A reference to a chemical entity from CHEBI, an exposure concept from ECTO, or an environmental material from ENVO (e.g. particulate matter, which is an ENVO concept, not a CHEBI chemical).
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/EHS-Data-Standards/assay_base',
         'id_prefixes': ['CHEBI', 'ECTO', 'ENVO'],
         'slot_usage': {'id': {'name': 'id',
                               'pattern': '^(CHEBI:\\d+|ECTO:\\d{7}|ENVO:\\d{8})$'}}})

    id: str = Field(default=..., description="""A unique identifier for the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Unit']} })
    name: Optional[str] = Field(default=None, description="""A human-readable name for the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Unit'], 'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A detailed description of the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing'], 'slot_uri': 'schema:description'} })

    @field_validator('id')
    def pattern_id(cls, v):
        pattern=re.compile(r"^(CHEBI:\d+|ECTO:\d{7}|ENVO:\d{8})$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.search(element):
                    err_msg = f"Invalid id format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.search(v):
            err_msg = f"Invalid id format: {v}"
            raise ValueError(err_msg)
        return v


class AnatomicalEntityReference(NamedThing):
    """
    A reference to an anatomical entity from UBERON.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/EHS-Data-Standards/assay_base',
         'id_prefixes': ['UBERON'],
         'slot_usage': {'id': {'name': 'id', 'pattern': '^UBERON:\\d{7}$'}}})

    id: str = Field(default=..., description="""A unique identifier for the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Unit']} })
    name: Optional[str] = Field(default=None, description="""A human-readable name for the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Unit'], 'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A detailed description of the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing'], 'slot_uri': 'schema:description'} })

    @field_validator('id')
    def pattern_id(cls, v):
        pattern=re.compile(r"^UBERON:\d{7}$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.search(element):
                    err_msg = f"Invalid id format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.search(v):
            err_msg = f"Invalid id format: {v}"
            raise ValueError(err_msg)
        return v


class ExposureCondition(NamedThing):
    """
    A structured description of an exposure or treatment applied to a biological system. Captures what agent was applied, at what concentration, for how long, and when the measurement was taken relative to exposure.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/EHS-Data-Standards/assay_base'})

    exposure_agent: Optional[ChemicalEntityReference] = Field(default=None, description="""The chemical, biological, or environmental agent used for exposure or treatment. Reference to a CHEBI or ECTO ontology term.""", json_schema_extra = { "linkml_meta": {'bindings': [{'binds_value_of': 'id',
                       'obligation_level': 'REQUIRED',
                       'range': 'ChemicalEntityTerm'}],
         'domain_of': ['ExposureCondition']} })
    exposure_concentration: Optional[QuantityValue] = Field(default=None, description="""Concentration of the exposure agent applied.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ExposureCondition']} })
    exposure_duration: Optional[QuantityValue] = Field(default=None, description="""Duration of exposure or treatment.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ExposureCondition']} })
    timing_post_exposure: Optional[QuantityValue] = Field(default=None, description="""Time after exposure when the measurement was taken. Used to capture the temporal relationship between exposure and assay readout.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ExposureCondition']} })
    id: str = Field(default=..., description="""A unique identifier for the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Unit']} })
    name: Optional[str] = Field(default=None, description="""A human-readable name for the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Unit'], 'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A detailed description of the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing'], 'slot_uri': 'schema:description'} })


class ResponseComparison(NamedThing):
    """
    An analysis-layer record describing the change in a measured response between a control/baseline group and a treated group. Lives alongside the extracted assay data rather than inside it: papers report changes in many forms (absolute difference, percent change, fold change, ratio), and downstream models need a single change value with an uncertainty measure. References the control and treated output records by id, names the measurement being compared, and states the kind, direction, and size of the change. Use derivation to record whether the change was reported in the paper or computed afterwards.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/EHS-Data-Standards/assay_base'})

    derived_from_assay: Optional[str] = Field(default=None, description="""Reference (by id) to the assay whose output records this comparison is derived from.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ResponseComparison']} })
    compared_measurement: Optional[str] = Field(default=None, description="""The name of the measurement slot being compared (e.g., \"total_lung_capacity\", \"beat_frequency_hz\"), matching the slot name in the referenced output records.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ResponseComparison']} })
    control_output: Optional[str] = Field(default=None, description="""Reference (by id) to the AssayOutputMeasurement record for the control or baseline group.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ResponseComparison']} })
    treated_output: Optional[str] = Field(default=None, description="""Reference (by id) to the AssayOutputMeasurement record for the treated group.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ResponseComparison']} })
    change_type: Optional[ChangeTypeEnum] = Field(default=None, description="""How the change is expressed: an absolute difference, a percent change, a fold change, or a ratio. Papers report changes in different forms; this makes the form explicit so values can be compared or converted downstream.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ResponseComparison']} })
    change_direction: Optional[ChangeDirectionEnum] = Field(default=None, description="""Direction of the change in the treated group relative to control.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ResponseComparison']} })
    change_value: Optional[QuantityValue] = Field(default=None, description="""The size of the change, with its unit and (when reported) its uncertainty. For a percent change the unit is percent; for an absolute difference it is the measurement's unit; fold changes and ratios are dimensionless.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ResponseComparison']} })
    p_value: Optional[float] = Field(default=None, description="""Reported p-value for the comparison, when available.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ResponseComparison']} })
    statistical_test: Optional[str] = Field(default=None, description="""Statistical test used for the comparison (e.g., t-test, ANOVA), when reported.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ResponseComparison']} })
    derivation: Optional[DerivationEnum] = Field(default=None, description="""Whether this change was reported directly in the paper or computed afterwards from the extracted control and treated values.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ResponseComparison']} })
    id: str = Field(default=..., description="""A unique identifier for the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Unit']} })
    name: Optional[str] = Field(default=None, description="""A human-readable name for the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Unit'], 'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A detailed description of the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing'], 'slot_uri': 'schema:description'} })


class CellularSystem(ModelSystem):
    """
    Cell-based model systems that use living cells to model biological processes.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/EHS-Data-Standards/assay_base'})

    cell_line: Optional[CellLine] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['CellularSystem']} })
    primary_cell: Optional[CellTypeReference] = Field(default=None, json_schema_extra = { "linkml_meta": {'bindings': [{'binds_value_of': 'id',
                       'obligation_level': 'REQUIRED',
                       'range': 'CellTypeTerm'}],
         'domain_of': ['CellularSystem']} })
    cell_type: Optional[CellTypeReference] = Field(default=None, description="""The cell type being studied. Reference to a Cell Ontology (CL) term. Used on CellularSystem and CellLine to describe the cell identity.""", json_schema_extra = { "linkml_meta": {'bindings': [{'binds_value_of': 'id',
                       'obligation_level': 'REQUIRED',
                       'range': 'CellTypeTerm'}],
         'domain_of': ['CellularSystem', 'CellLine'],
         'slot_uri': 'EFO:0000324'} })
    anatomical_origin: Optional[AnatomicalEntityReference] = Field(default=None, json_schema_extra = { "linkml_meta": {'bindings': [{'binds_value_of': 'id',
                       'obligation_level': 'REQUIRED',
                       'range': 'AnatomicalEntityTerm'}],
         'domain_of': ['CellularSystem']} })
    cell_culture_growth_mode: Optional[CellCultureGrowthModeEnum] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['CellularSystem', 'CellCultureConditions']} })
    substrate_type: Optional[SubstrateTypeEnum] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['CellularSystem', 'CellCultureConditions']} })
    confluence_level: Optional[QuantityValue] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['CellularSystem']} })
    passage_number: Optional[int] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['CellularSystem', 'CellCultureConditions']} })
    seeding_density: Optional[QuantityValue] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['CellularSystem']} })
    coating: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['CellularSystem']} })
    matrix_composition: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['CellularSystem']} })
    size_range: Optional[QuantityRange] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['CellularSystem']} })
    organoid_type: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['CellularSystem']} })
    cell_type_ratios: Optional[list[str]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['CellularSystem', 'CiliaryFunctionOutput']} })
    culture_conditions: Optional[CellCultureConditions] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['CellularSystem']} })
    culture_media: Optional[CellCultureMedium] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['CellularSystem', 'CellCultureConditions']} })
    days_at_differentiation: Optional[int] = Field(default=None, description="""Days at air-liquid interface or differentiation stage.""", json_schema_extra = { "linkml_meta": {'domain_of': ['CellularSystem']} })
    donor_info: Optional[str] = Field(default=None, description="""Information about cell donor (e.g., healthy non-smoker, CF patient, age, anatomical region).""", json_schema_extra = { "linkml_meta": {'domain_of': ['CellularSystem']} })
    replicates_per_donor: Optional[int] = Field(default=None, description="""Number of biological replicates per donor.""", json_schema_extra = { "linkml_meta": {'domain_of': ['CellularSystem', 'CellCultureConditions']} })
    subject_type: Literal["CellularSystem"] = Field(default="CellularSystem", description="""The specific type of study subject. Used to designate which concrete class (e.g., CellularSystem, InVivoSubject) is instantiated for polymorphic study_subject slots.""", json_schema_extra = { "linkml_meta": {'designates_type': True, 'domain_of': ['StudySubject']} })
    species: Optional[SpeciesReference] = Field(default=None, description="""The species of origin for the cells, organism, or population being studied. Reference to NCBITaxon term. Applies to any study subject: a human cohort records Homo sapiens here just as a cell line records its species of origin.""", json_schema_extra = { "linkml_meta": {'aliases': ['model_species'],
         'bindings': [{'binds_value_of': 'id',
                       'obligation_level': 'REQUIRED',
                       'range': 'SpeciesTerm'}],
         'domain_of': ['StudySubject', 'CellLine']} })
    id: str = Field(default=..., description="""A unique identifier for the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Unit']} })
    name: Optional[str] = Field(default=None, description="""A human-readable name for the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Unit'], 'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A detailed description of the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing'], 'slot_uri': 'schema:description'} })


class CellLine(NamedThing):
    """
    A cell line - a genetically stable cultured cell population.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/EHS-Data-Standards/assay_base',
         'id_prefixes': ['CLO'],
         'slot_usage': {'id': {'name': 'id', 'pattern': '^CLO:\\d{7}$'}}})

    cell_type: Optional[CellTypeReference] = Field(default=None, description="""The cell type being studied. Reference to a Cell Ontology (CL) term. Used on CellularSystem and CellLine to describe the cell identity.""", json_schema_extra = { "linkml_meta": {'bindings': [{'binds_value_of': 'id',
                       'obligation_level': 'REQUIRED',
                       'range': 'CellTypeTerm'}],
         'domain_of': ['CellularSystem', 'CellLine'],
         'slot_uri': 'EFO:0000324'} })
    species: Optional[SpeciesReference] = Field(default=None, description="""The species of origin for the cells, organism, or population being studied. Reference to NCBITaxon term. Applies to any study subject: a human cohort records Homo sapiens here just as a cell line records its species of origin.""", json_schema_extra = { "linkml_meta": {'aliases': ['model_species'],
         'bindings': [{'binds_value_of': 'id',
                       'obligation_level': 'REQUIRED',
                       'range': 'SpeciesTerm'}],
         'domain_of': ['StudySubject', 'CellLine']} })
    tissue_origin: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['CellLine']} })
    disease_state: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['InVivoSubject', 'CellLine']} })
    supplier: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['CellLine']} })
    catalog_number: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['CellLine', 'CellCultureMedium', 'MediumSupplement']} })
    authentication_method: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['CellLine']} })
    mycoplasma_status: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['CellLine']} })
    id: str = Field(default=..., description="""A unique identifier for the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Unit']} })
    name: Optional[str] = Field(default=None, description="""A human-readable name for the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Unit'], 'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A detailed description of the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing'], 'slot_uri': 'schema:description'} })

    @field_validator('id')
    def pattern_id(cls, v):
        pattern=re.compile(r"^CLO:\d{7}$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.search(element):
                    err_msg = f"Invalid id format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.search(v):
            err_msg = f"Invalid id format: {v}"
            raise ValueError(err_msg)
        return v


class CellCultureConditions(NamedThing):
    """
    Detailed cell culture parameters including medium, environment, and timing.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'exact_mappings': ['CLO:0037334'],
         'from_schema': 'https://w3id.org/EHS-Data-Standards/assay_base'})

    culture_media: Optional[CellCultureMedium] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['CellularSystem', 'CellCultureConditions']} })
    days_at_air_liquid_interface: Optional[int] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['CellCultureConditions']} })
    passage_number: Optional[int] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['CellularSystem', 'CellCultureConditions']} })
    substrate_type: Optional[SubstrateTypeEnum] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['CellularSystem', 'CellCultureConditions']} })
    cell_culture_growth_mode: Optional[CellCultureGrowthModeEnum] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['CellularSystem', 'CellCultureConditions']} })
    donor_count: Optional[int] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['CellCultureConditions']} })
    replicates_per_donor: Optional[int] = Field(default=None, description="""Number of biological replicates per donor.""", json_schema_extra = { "linkml_meta": {'domain_of': ['CellularSystem', 'CellCultureConditions']} })
    id: str = Field(default=..., description="""A unique identifier for the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Unit']} })
    name: Optional[str] = Field(default=None, description="""A human-readable name for the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Unit'], 'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A detailed description of the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing'], 'slot_uri': 'schema:description'} })


class CellCultureMedium(NamedThing):
    """
    Detailed formulation of cell culture medium including base medium and supplements.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/EHS-Data-Standards/assay_base'})

    base_medium: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['CellCultureMedium']} })
    serum_type: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['CellCultureMedium']} })
    serum_concentration: Optional[QuantityValue] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['CellCultureMedium']} })
    supplements: Optional[list[MediumSupplement]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['CellCultureMedium']} })
    osmolality: Optional[QuantityValue] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['CellCultureMedium']} })
    manufacturer: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['CellCultureMedium', 'MediumSupplement']} })
    catalog_number: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['CellLine', 'CellCultureMedium', 'MediumSupplement']} })
    lot_number: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['CellCultureMedium']} })
    preparation_date: Optional[date] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['CellCultureMedium']} })
    id: str = Field(default=..., description="""A unique identifier for the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Unit']} })
    name: Optional[str] = Field(default=None, description="""A human-readable name for the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Unit'], 'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A detailed description of the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing'], 'slot_uri': 'schema:description'} })


class MediumSupplement(NamedThing):
    """
    Supplement or additive to cell culture medium.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/EHS-Data-Standards/assay_base'})

    supplement_type: Optional[SupplementTypeEnum] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['MediumSupplement']} })
    concentration: Optional[QuantityValue] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['MediumSupplement']} })
    manufacturer: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['CellCultureMedium', 'MediumSupplement']} })
    catalog_number: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['CellLine', 'CellCultureMedium', 'MediumSupplement']} })
    id: str = Field(default=..., description="""A unique identifier for the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Unit']} })
    name: Optional[str] = Field(default=None, description="""A human-readable name for the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Unit'], 'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A detailed description of the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing'], 'slot_uri': 'schema:description'} })


class QuantityRange(ConfiguredBaseModel):
    """
    A range of quantity values with minimum and maximum bounds.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/EHS-Data-Standards/assay_base'})

    min_value: Optional[QuantityValue] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['QuantityRange']} })
    max_value: Optional[QuantityValue] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['QuantityRange']} })
    unit: Optional[Unit] = Field(default=None, description="""The unit of measurement.""", json_schema_extra = { "linkml_meta": {'bindings': [{'binds_value_of': 'id',
                       'obligation_level': 'REQUIRED',
                       'range': 'UnitTerm'}],
         'domain_of': ['QuantityValue', 'Variability', 'QuantityRange']} })


class CiliaryFunctionAssay(Assay):
    """
    Assay for measuring ciliary function including beat frequency, active area, cilia morphology, and ciliated cell populations. Informs on Key Event: \"Decreased ciliary function\" in respiratory AOPs.
    CONTEXT: Can be performed in vitro (tissue slices, spheroids) or in vivo (often using optical coherence tomography).
    TIER 1 slots (critical): beat_frequency_hz, active_area_percentage, cilia_length, cilia_per_cell, percentage_ciliated_cells, cell_type_ratios,
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'annotations': {'supported_contexts': {'tag': 'supported_contexts',
                                                'value': 'in_vitro_or_in_vivo'}},
         'from_schema': 'https://w3id.org/EHS-Data-Standards/assay_microschemas',
         'slot_usage': {'has_specified_output': {'name': 'has_specified_output',
                                                 'range': 'CiliaryFunctionOutput'},
                        'study_subject': {'description': 'Can be ModelSystem (in vitro '
                                                         '- ALI cultures, tissue '
                                                         'slices, spheroids) or '
                                                         'InVivoSubject (in vivo - OCT '
                                                         'measurements)',
                                          'name': 'study_subject',
                                          'range': 'StudySubject'}}})

    analysis_software: Optional[str] = Field(default=None, description="""Software used for analysis (e.g., SAVA, Cilia FA).""", json_schema_extra = { "linkml_meta": {'domain_of': ['CiliaryFunctionAssay']} })
    airway_region: Optional[str] = Field(default=None, description="""Region of airway from which cells originated.""", json_schema_extra = { "linkml_meta": {'domain_of': ['CiliaryFunctionAssay']} })
    informs_on_key_event: Optional[KeyEvent] = Field(default=None, description="""The Key Event that this assay provides evidence for. This establishes the mechanistic connection between the assay measurements and the Adverse Outcome Pathway framework. Multiple assays can inform on the same key event, providing converging evidence.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Assay']} })
    study_subject: Optional[Union[StudySubject,ModelSystem,InVivoSubject,PopulationSubject,CellularSystem]] = Field(default=None, description="""Can be ModelSystem (in vitro - ALI cultures, tissue slices, spheroids) or InVivoSubject (in vivo - OCT measurements)""", json_schema_extra = { "linkml_meta": {'domain_of': ['Assay']} })
    has_exposure_condition: Optional[list[ExposureCondition]] = Field(default=None, description="""The exposure condition(s) applied to the study subject. Captures the agent, concentration, duration, and timing of exposure/treatment. Multivalued to support co-exposures or dose-response series.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Assay']} })
    follows_protocols: Optional[list[Union[Protocol,ImagingProtocol,StainingProtocol,SpirometryProtocol,MolecularAssayProtocol]]] = Field(default=None, description="""The Protocol(s) that this assay follows. Any Protocol or Protocol subclass (ImagingProtocol, StainingProtocol, SpirometryProtocol, MolecularAssayProtocol) is valid. Use this for general protocol references; assay subclasses also have typed protocol slots for domain-specific protocols.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Assay']} })
    has_specified_output: Optional[list[CiliaryFunctionOutput]] = Field(default=None, description="""The measurement results produced by this assay — the specified output of a planned process (OBI). Contains the domain-specific measurement values (e.g., beat frequency, cilia length for CiliaryFunctionAssay). Multivalued: one output record per experimental condition or group, so a control group and each treatment concentration in a dose-response series each get their own record (marked with experimental_group and linked to the exposure via measured_under).""", json_schema_extra = { "linkml_meta": {'domain_of': ['Assay'], 'exact_mappings': ['OBI:0000299']} })
    assay_date: Optional[date] = Field(default=None, description="""Date when the assay was performed.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Assay']} })
    evidence: Optional[list[EvidenceItem]] = Field(default=None, description="""Evidence items backing this object's claims. Each one carries an exact quote from a cited publication.""", json_schema_extra = { "linkml_meta": {'domain_of': ['KeyEvent',
                       'KeyEventRelationship',
                       'Assay',
                       'AssayOutputMeasurement',
                       'ModelExecution'],
         'recommended': True} })
    id: str = Field(default=..., description="""A unique identifier for the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Unit']} })
    name: Optional[str] = Field(default=None, description="""A human-readable name for the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Unit'], 'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A detailed description of the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing'], 'slot_uri': 'schema:description'} })


class CiliaryFunctionOutput(AssayOutputMeasurement):
    """
    Measurement results from a ciliary function assay. Contains the measured values for ciliary beat frequency, active area, cilia morphology, and ciliated cell populations.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/EHS-Data-Standards/assay_microschemas'})

    beat_frequency_hz: Optional[QuantityValue] = Field(default=None, description="""Ciliary beat frequency measured in Hz. TIER 1 - critical for assessing ciliary function.""", json_schema_extra = { "linkml_meta": {'domain_of': ['CiliaryFunctionOutput']} })
    active_area_percentage: Optional[QuantityValue] = Field(default=None, description="""Percentage of epithelial surface with actively beating cilia. TIER 1 - critical for assessing ciliary coverage.""", json_schema_extra = { "linkml_meta": {'domain_of': ['CiliaryFunctionOutput']} })
    cilia_length: Optional[QuantityValue] = Field(default=None, description="""Length of cilia measured in micrometers. TIER 1 - morphological assessment of cilia.""", json_schema_extra = { "linkml_meta": {'domain_of': ['CiliaryFunctionOutput']} })
    cilia_per_cell: Optional[QuantityValue] = Field(default=None, description="""Number of cilia per ciliated cell. TIER 1.""", json_schema_extra = { "linkml_meta": {'domain_of': ['CiliaryFunctionOutput']} })
    percentage_ciliated_cells: Optional[QuantityValue] = Field(default=None, description="""Percentage of cells that are ciliated. TIER 1 - critical for understanding ciliated cell populations.""", json_schema_extra = { "linkml_meta": {'domain_of': ['CiliaryFunctionOutput']} })
    cell_type_ratios: Optional[list[str]] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['CellularSystem', 'CiliaryFunctionOutput']} })
    ciliary_motion_patterns: Optional[CiliaryMotionPatternEnum] = Field(default=None, description="""Patterns of ciliary motion (coordinated, dyskinetic, immotile). TIER 2 - supporting information.""", json_schema_extra = { "linkml_meta": {'domain_of': ['CiliaryFunctionOutput']} })
    ciliary_beat_amplitude: Optional[QuantityValue] = Field(default=None, description="""Amplitude of ciliary beat. TIER 2.""", json_schema_extra = { "linkml_meta": {'domain_of': ['CiliaryFunctionOutput']} })
    evidence: Optional[list[EvidenceItem]] = Field(default=None, description="""Evidence items backing this object's claims. Each one carries an exact quote from a cited publication.""", json_schema_extra = { "linkml_meta": {'domain_of': ['KeyEvent',
                       'KeyEventRelationship',
                       'Assay',
                       'AssayOutputMeasurement',
                       'ModelExecution'],
         'recommended': True} })
    experimental_group: Optional[ExperimentalGroupEnum] = Field(default=None, description="""The role of this output record's group in the experimental design: control, vehicle control, baseline, treated, recovery, or sham. Lets extraction distinguish the control/baseline response from the treated response so a change relative to control can be assembled downstream.""", json_schema_extra = { "linkml_meta": {'domain_of': ['AssayOutputMeasurement']} })
    measured_under: Optional[str] = Field(default=None, description="""Reference (by id) to the specific ExposureCondition this output record was measured under. Links each set of response values to the concentration/treatment it corresponds to, so a dose-response series keeps each response paired with its exposure level. The referenced condition should be listed in the assay's has_exposure_condition.""", json_schema_extra = { "linkml_meta": {'domain_of': ['AssayOutputMeasurement']} })
    data_in_figure_only: Optional[bool] = Field(default=None, description="""True when the quantitative values for this output record are reported only in a figure or chart and could not be read from the text. The record then documents that the endpoint was measured and where its data lives (via an evidence item's figure_reference and article_section), without numeric values. This keeps figure-only results visible to reviewers in the workbook instead of silently dropping them.""", json_schema_extra = { "linkml_meta": {'domain_of': ['AssayOutputMeasurement']} })
    id: str = Field(default=..., description="""A unique identifier for the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Unit']} })
    name: Optional[str] = Field(default=None, description="""A human-readable name for the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Unit'], 'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A detailed description of the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing'], 'slot_uri': 'schema:description'} })


class ASLAssay(Assay):
    """
    Assay for measuring airway surface liquid properties including ASL height, periciliary layer depth, and ion composition. Informs on Key Event: \"Decreased ASL height\" or \"Altered airway hydration\" in CF-related AOPs.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/EHS-Data-Standards/assay_microschemas',
         'slot_usage': {'has_specified_output': {'name': 'has_specified_output',
                                                 'range': 'ASLOutput'}}})

    informs_on_key_event: Optional[KeyEvent] = Field(default=None, description="""The Key Event that this assay provides evidence for. This establishes the mechanistic connection between the assay measurements and the Adverse Outcome Pathway framework. Multiple assays can inform on the same key event, providing converging evidence.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Assay']} })
    study_subject: Optional[Union[StudySubject,ModelSystem,InVivoSubject,PopulationSubject,CellularSystem]] = Field(default=None, description="""The subject of the study — what the assay is performed on. Can be a ModelSystem (e.g., CellularSystem), an InVivoSubject, or a PopulationSubject. The type of subject determines which context slots are available.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Assay']} })
    has_exposure_condition: Optional[list[ExposureCondition]] = Field(default=None, description="""The exposure condition(s) applied to the study subject. Captures the agent, concentration, duration, and timing of exposure/treatment. Multivalued to support co-exposures or dose-response series.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Assay']} })
    follows_protocols: Optional[list[Union[Protocol,ImagingProtocol,StainingProtocol,SpirometryProtocol,MolecularAssayProtocol]]] = Field(default=None, description="""The Protocol(s) that this assay follows. Any Protocol or Protocol subclass (ImagingProtocol, StainingProtocol, SpirometryProtocol, MolecularAssayProtocol) is valid. Use this for general protocol references; assay subclasses also have typed protocol slots for domain-specific protocols.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Assay']} })
    has_specified_output: Optional[list[ASLOutput]] = Field(default=None, description="""The measurement results produced by this assay — the specified output of a planned process (OBI). Contains the domain-specific measurement values (e.g., beat frequency, cilia length for CiliaryFunctionAssay). Multivalued: one output record per experimental condition or group, so a control group and each treatment concentration in a dose-response series each get their own record (marked with experimental_group and linked to the exposure via measured_under).""", json_schema_extra = { "linkml_meta": {'domain_of': ['Assay'], 'exact_mappings': ['OBI:0000299']} })
    assay_date: Optional[date] = Field(default=None, description="""Date when the assay was performed.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Assay']} })
    evidence: Optional[list[EvidenceItem]] = Field(default=None, description="""Evidence items backing this object's claims. Each one carries an exact quote from a cited publication.""", json_schema_extra = { "linkml_meta": {'domain_of': ['KeyEvent',
                       'KeyEventRelationship',
                       'Assay',
                       'AssayOutputMeasurement',
                       'ModelExecution'],
         'recommended': True} })
    id: str = Field(default=..., description="""A unique identifier for the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Unit']} })
    name: Optional[str] = Field(default=None, description="""A human-readable name for the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Unit'], 'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A detailed description of the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing'], 'slot_uri': 'schema:description'} })


class ASLOutput(AssayOutputMeasurement):
    """
    Measurement results from an airway surface liquid assay. Contains the measured values for ASL height, periciliary layer depth, and ion composition.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/EHS-Data-Standards/assay_microschemas'})

    asl_height_um: Optional[QuantityValue] = Field(default=None, description="""Airway surface liquid height in micrometers. TIER 1 - primary measurement for ASL assays.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ASLOutput']} })
    periciliary_layer_depth: Optional[QuantityValue] = Field(default=None, description="""Depth of the periciliary layer in micrometers. TIER 1 - helps give confidence to the outcome.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ASLOutput']} })
    mucus_layer_thickness: Optional[QuantityValue] = Field(default=None, description="""Thickness of the mucus gel layer in micrometers. TIER 2.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ASLOutput', 'MucociliaryClearanceOutput']} })
    ion_composition: Optional[str] = Field(default=None, description="""Ionic composition (Cl-, Na+, K+). TIER 3 - not critical for comparison but relevant for mechanism.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ASLOutput']} })
    asl_ph: Optional[QuantityValue] = Field(default=None, description="""pH of airway surface liquid. TIER 3.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ASLOutput']} })
    evidence: Optional[list[EvidenceItem]] = Field(default=None, description="""Evidence items backing this object's claims. Each one carries an exact quote from a cited publication.""", json_schema_extra = { "linkml_meta": {'domain_of': ['KeyEvent',
                       'KeyEventRelationship',
                       'Assay',
                       'AssayOutputMeasurement',
                       'ModelExecution'],
         'recommended': True} })
    experimental_group: Optional[ExperimentalGroupEnum] = Field(default=None, description="""The role of this output record's group in the experimental design: control, vehicle control, baseline, treated, recovery, or sham. Lets extraction distinguish the control/baseline response from the treated response so a change relative to control can be assembled downstream.""", json_schema_extra = { "linkml_meta": {'domain_of': ['AssayOutputMeasurement']} })
    measured_under: Optional[str] = Field(default=None, description="""Reference (by id) to the specific ExposureCondition this output record was measured under. Links each set of response values to the concentration/treatment it corresponds to, so a dose-response series keeps each response paired with its exposure level. The referenced condition should be listed in the assay's has_exposure_condition.""", json_schema_extra = { "linkml_meta": {'domain_of': ['AssayOutputMeasurement']} })
    data_in_figure_only: Optional[bool] = Field(default=None, description="""True when the quantitative values for this output record are reported only in a figure or chart and could not be read from the text. The record then documents that the endpoint was measured and where its data lives (via an evidence item's figure_reference and article_section), without numeric values. This keeps figure-only results visible to reviewers in the workbook instead of silently dropping them.""", json_schema_extra = { "linkml_meta": {'domain_of': ['AssayOutputMeasurement']} })
    id: str = Field(default=..., description="""A unique identifier for the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Unit']} })
    name: Optional[str] = Field(default=None, description="""A human-readable name for the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Unit'], 'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A detailed description of the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing'], 'slot_uri': 'schema:description'} })


class MucociliaryClearanceAssay(Assay):
    """
    Assay for measuring mucociliary clearance and transport. Informs on Key Event: \"Impaired mucociliary clearance\" in respiratory AOPs. TIER 1 slots (critical): transport_rate, directionality.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/EHS-Data-Standards/assay_microschemas',
         'slot_usage': {'has_specified_output': {'name': 'has_specified_output',
                                                 'range': 'MucociliaryClearanceOutput'}}})

    mucus_composition: Optional[str] = Field(default=None, description="""Composition of mucus. TIER 2 per feedback.""", json_schema_extra = { "linkml_meta": {'domain_of': ['MucociliaryClearanceAssay']} })
    informs_on_key_event: Optional[KeyEvent] = Field(default=None, description="""The Key Event that this assay provides evidence for. This establishes the mechanistic connection between the assay measurements and the Adverse Outcome Pathway framework. Multiple assays can inform on the same key event, providing converging evidence.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Assay']} })
    study_subject: Optional[Union[StudySubject,ModelSystem,InVivoSubject,PopulationSubject,CellularSystem]] = Field(default=None, description="""The subject of the study — what the assay is performed on. Can be a ModelSystem (e.g., CellularSystem), an InVivoSubject, or a PopulationSubject. The type of subject determines which context slots are available.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Assay']} })
    has_exposure_condition: Optional[list[ExposureCondition]] = Field(default=None, description="""The exposure condition(s) applied to the study subject. Captures the agent, concentration, duration, and timing of exposure/treatment. Multivalued to support co-exposures or dose-response series.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Assay']} })
    follows_protocols: Optional[list[Union[Protocol,ImagingProtocol,StainingProtocol,SpirometryProtocol,MolecularAssayProtocol]]] = Field(default=None, description="""The Protocol(s) that this assay follows. Any Protocol or Protocol subclass (ImagingProtocol, StainingProtocol, SpirometryProtocol, MolecularAssayProtocol) is valid. Use this for general protocol references; assay subclasses also have typed protocol slots for domain-specific protocols.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Assay']} })
    has_specified_output: Optional[list[MucociliaryClearanceOutput]] = Field(default=None, description="""The measurement results produced by this assay — the specified output of a planned process (OBI). Contains the domain-specific measurement values (e.g., beat frequency, cilia length for CiliaryFunctionAssay). Multivalued: one output record per experimental condition or group, so a control group and each treatment concentration in a dose-response series each get their own record (marked with experimental_group and linked to the exposure via measured_under).""", json_schema_extra = { "linkml_meta": {'domain_of': ['Assay'], 'exact_mappings': ['OBI:0000299']} })
    assay_date: Optional[date] = Field(default=None, description="""Date when the assay was performed.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Assay']} })
    evidence: Optional[list[EvidenceItem]] = Field(default=None, description="""Evidence items backing this object's claims. Each one carries an exact quote from a cited publication.""", json_schema_extra = { "linkml_meta": {'domain_of': ['KeyEvent',
                       'KeyEventRelationship',
                       'Assay',
                       'AssayOutputMeasurement',
                       'ModelExecution'],
         'recommended': True} })
    id: str = Field(default=..., description="""A unique identifier for the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Unit']} })
    name: Optional[str] = Field(default=None, description="""A human-readable name for the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Unit'], 'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A detailed description of the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing'], 'slot_uri': 'schema:description'} })


class MucociliaryClearanceOutput(AssayOutputMeasurement):
    """
    Measurement results from a mucociliary clearance assay. Contains the measured values for transport rate, directionality, and clearance metrics.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/EHS-Data-Standards/assay_microschemas'})

    transport_rate: Optional[QuantityValue] = Field(default=None, description="""Mucociliary transport rate. TIER 1 - primary outcome measure for MCC assays.""", json_schema_extra = { "linkml_meta": {'domain_of': ['MucociliaryClearanceOutput']} })
    transport_directionality: Optional[DirectionalityEnum] = Field(default=None, description="""Directionality of mucociliary transport. TIER 1.""", json_schema_extra = { "linkml_meta": {'domain_of': ['MucociliaryClearanceOutput']} })
    mucus_layer_thickness: Optional[QuantityValue] = Field(default=None, description="""Thickness of the mucus gel layer in micrometers. TIER 2.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ASLOutput', 'MucociliaryClearanceOutput']} })
    percentage_active_transport: Optional[QuantityValue] = Field(default=None, description="""Percentage of area showing active transport. TIER 2.""", json_schema_extra = { "linkml_meta": {'domain_of': ['MucociliaryClearanceOutput']} })
    particle_clearance_time: Optional[QuantityValue] = Field(default=None, description="""Time for particle clearance. TIER 2.""", json_schema_extra = { "linkml_meta": {'domain_of': ['MucociliaryClearanceOutput']} })
    evidence: Optional[list[EvidenceItem]] = Field(default=None, description="""Evidence items backing this object's claims. Each one carries an exact quote from a cited publication.""", json_schema_extra = { "linkml_meta": {'domain_of': ['KeyEvent',
                       'KeyEventRelationship',
                       'Assay',
                       'AssayOutputMeasurement',
                       'ModelExecution'],
         'recommended': True} })
    experimental_group: Optional[ExperimentalGroupEnum] = Field(default=None, description="""The role of this output record's group in the experimental design: control, vehicle control, baseline, treated, recovery, or sham. Lets extraction distinguish the control/baseline response from the treated response so a change relative to control can be assembled downstream.""", json_schema_extra = { "linkml_meta": {'domain_of': ['AssayOutputMeasurement']} })
    measured_under: Optional[str] = Field(default=None, description="""Reference (by id) to the specific ExposureCondition this output record was measured under. Links each set of response values to the concentration/treatment it corresponds to, so a dose-response series keeps each response paired with its exposure level. The referenced condition should be listed in the assay's has_exposure_condition.""", json_schema_extra = { "linkml_meta": {'domain_of': ['AssayOutputMeasurement']} })
    data_in_figure_only: Optional[bool] = Field(default=None, description="""True when the quantitative values for this output record are reported only in a figure or chart and could not be read from the text. The record then documents that the endpoint was measured and where its data lives (via an evidence item's figure_reference and article_section), without numeric values. This keeps figure-only results visible to reviewers in the workbook instead of silently dropping them.""", json_schema_extra = { "linkml_meta": {'domain_of': ['AssayOutputMeasurement']} })
    id: str = Field(default=..., description="""A unique identifier for the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Unit']} })
    name: Optional[str] = Field(default=None, description="""A human-readable name for the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Unit'], 'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A detailed description of the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing'], 'slot_uri': 'schema:description'} })


class OxidativeStressAssay(Assay):
    """
    Assay for measuring oxidative stress markers. Informs on Key Event: \"Increased oxidative stress\" - often a Molecular Initiating Event (MIE) in respiratory toxicology AOPs. TIER 1 slots (critical): All surrogate markers for oxidative stress. Multiple detection methods expected - no single \"best\" for lung function.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/EHS-Data-Standards/assay_microschemas',
         'slot_usage': {'has_specified_output': {'name': 'has_specified_output',
                                                 'range': 'OxidativeStressOutput'}}})

    ros_probe_type: Optional[str] = Field(default=None, description="""Type of ROS probe used (DCFDA, DHE, MitoSOX, etc.). TIER 1 - varies by method.""", json_schema_extra = { "linkml_meta": {'domain_of': ['OxidativeStressAssay']} })
    informs_on_key_event: Optional[KeyEvent] = Field(default=None, description="""The Key Event that this assay provides evidence for. This establishes the mechanistic connection between the assay measurements and the Adverse Outcome Pathway framework. Multiple assays can inform on the same key event, providing converging evidence.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Assay']} })
    study_subject: Optional[Union[StudySubject,ModelSystem,InVivoSubject,PopulationSubject,CellularSystem]] = Field(default=None, description="""The subject of the study — what the assay is performed on. Can be a ModelSystem (e.g., CellularSystem), an InVivoSubject, or a PopulationSubject. The type of subject determines which context slots are available.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Assay']} })
    has_exposure_condition: Optional[list[ExposureCondition]] = Field(default=None, description="""The exposure condition(s) applied to the study subject. Captures the agent, concentration, duration, and timing of exposure/treatment. Multivalued to support co-exposures or dose-response series.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Assay']} })
    follows_protocols: Optional[list[Union[Protocol,ImagingProtocol,StainingProtocol,SpirometryProtocol,MolecularAssayProtocol]]] = Field(default=None, description="""The Protocol(s) that this assay follows. Any Protocol or Protocol subclass (ImagingProtocol, StainingProtocol, SpirometryProtocol, MolecularAssayProtocol) is valid. Use this for general protocol references; assay subclasses also have typed protocol slots for domain-specific protocols.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Assay']} })
    has_specified_output: Optional[list[OxidativeStressOutput]] = Field(default=None, description="""The measurement results produced by this assay — the specified output of a planned process (OBI). Contains the domain-specific measurement values (e.g., beat frequency, cilia length for CiliaryFunctionAssay). Multivalued: one output record per experimental condition or group, so a control group and each treatment concentration in a dose-response series each get their own record (marked with experimental_group and linked to the exposure via measured_under).""", json_schema_extra = { "linkml_meta": {'domain_of': ['Assay'], 'exact_mappings': ['OBI:0000299']} })
    assay_date: Optional[date] = Field(default=None, description="""Date when the assay was performed.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Assay']} })
    evidence: Optional[list[EvidenceItem]] = Field(default=None, description="""Evidence items backing this object's claims. Each one carries an exact quote from a cited publication.""", json_schema_extra = { "linkml_meta": {'domain_of': ['KeyEvent',
                       'KeyEventRelationship',
                       'Assay',
                       'AssayOutputMeasurement',
                       'ModelExecution'],
         'recommended': True} })
    id: str = Field(default=..., description="""A unique identifier for the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Unit']} })
    name: Optional[str] = Field(default=None, description="""A human-readable name for the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Unit'], 'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A detailed description of the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing'], 'slot_uri': 'schema:description'} })


class OxidativeStressOutput(AssayOutputMeasurement):
    """
    Measurement results from an oxidative stress assay. Contains all surrogate markers for oxidative stress including ROS levels, lipid peroxidation, protein oxidation, DNA damage, and antioxidant capacity.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/EHS-Data-Standards/assay_microschemas'})

    reactive_oxygen_species: Optional[QuantityValue] = Field(default=None, description="""ROS level as fold change or fluorescence intensity. TIER 1.""", json_schema_extra = { "linkml_meta": {'domain_of': ['OxidativeStressOutput']} })
    lipid_peroxidation: Optional[QuantityValue] = Field(default=None, description="""Lipid peroxidation level. TIER 1 - surrogate marker for OS.""", json_schema_extra = { "linkml_meta": {'domain_of': ['OxidativeStressOutput']} })
    malondialdehyde_level: Optional[QuantityValue] = Field(default=None, description="""MDA level - lipid peroxidation marker.""", json_schema_extra = { "linkml_meta": {'domain_of': ['OxidativeStressOutput']} })
    four_hydroxynonenal_level: Optional[QuantityValue] = Field(default=None, description="""4-HNE level - lipid peroxidation marker.""", json_schema_extra = { "linkml_meta": {'domain_of': ['OxidativeStressOutput']} })
    eight_isoprostane_level: Optional[QuantityValue] = Field(default=None, description="""8-isoprostane level.""", json_schema_extra = { "linkml_meta": {'domain_of': ['OxidativeStressOutput']} })
    protein_oxidation_markers: Optional[list[str]] = Field(default=None, description="""Protein oxidation markers (carbonyls, nitrotyrosine). TIER 1.""", json_schema_extra = { "linkml_meta": {'domain_of': ['OxidativeStressOutput']} })
    protein_carbonyl_content: Optional[QuantityValue] = Field(default=None, description="""Protein carbonyl content. TIER 1.""", json_schema_extra = { "linkml_meta": {'domain_of': ['OxidativeStressOutput']} })
    nitrotyrosine_level: Optional[QuantityValue] = Field(default=None, description="""Nitrotyrosine level. TIER 1.""", json_schema_extra = { "linkml_meta": {'domain_of': ['OxidativeStressOutput']} })
    dna_damage_markers: Optional[QuantityValue] = Field(default=None, description="""DNA damage markers (8-OHdG). TIER 1 - surrogate for OS.""", json_schema_extra = { "linkml_meta": {'domain_of': ['OxidativeStressOutput']} })
    eight_ohdg_level: Optional[QuantityValue] = Field(default=None, description="""8-OHdG level (DNA oxidation marker). TIER 1.""", json_schema_extra = { "linkml_meta": {'domain_of': ['OxidativeStressOutput']} })
    antioxidant_capacity: Optional[QuantityValue] = Field(default=None, description="""Total antioxidant capacity or GSH/GSSG ratio. TIER 1.""", json_schema_extra = { "linkml_meta": {'domain_of': ['OxidativeStressOutput']} })
    glutathione_ratio: Optional[QuantityValue] = Field(default=None, description="""GSH/GSSG ratio indicating antioxidant status. TIER 1.""", json_schema_extra = { "linkml_meta": {'domain_of': ['OxidativeStressOutput']} })
    antioxidant_enzyme_activities: Optional[str] = Field(default=None, description="""Antioxidant enzyme activities (SOD, catalase, GPx). TIER 1.""", json_schema_extra = { "linkml_meta": {'domain_of': ['OxidativeStressOutput']} })
    superoxide_dismutase_activity: Optional[QuantityValue] = Field(default=None, description="""SOD activity. TIER 1.""", json_schema_extra = { "linkml_meta": {'domain_of': ['OxidativeStressOutput']} })
    catalase_activity: Optional[QuantityValue] = Field(default=None, description="""Catalase activity. TIER 1.""", json_schema_extra = { "linkml_meta": {'domain_of': ['OxidativeStressOutput']} })
    glutathione_peroxidase_activity: Optional[QuantityValue] = Field(default=None, description="""GPx activity. TIER 1.""", json_schema_extra = { "linkml_meta": {'domain_of': ['OxidativeStressOutput']} })
    total_antioxidant_capacity: Optional[QuantityValue] = Field(default=None, description="""Total antioxidant capacity. TIER 1.""", json_schema_extra = { "linkml_meta": {'domain_of': ['OxidativeStressOutput']} })
    nrf2_activation: Optional[QuantityValue] = Field(default=None, description="""Nrf2 activation level. TIER 1.""", json_schema_extra = { "linkml_meta": {'domain_of': ['OxidativeStressOutput']} })
    evidence: Optional[list[EvidenceItem]] = Field(default=None, description="""Evidence items backing this object's claims. Each one carries an exact quote from a cited publication.""", json_schema_extra = { "linkml_meta": {'domain_of': ['KeyEvent',
                       'KeyEventRelationship',
                       'Assay',
                       'AssayOutputMeasurement',
                       'ModelExecution'],
         'recommended': True} })
    experimental_group: Optional[ExperimentalGroupEnum] = Field(default=None, description="""The role of this output record's group in the experimental design: control, vehicle control, baseline, treated, recovery, or sham. Lets extraction distinguish the control/baseline response from the treated response so a change relative to control can be assembled downstream.""", json_schema_extra = { "linkml_meta": {'domain_of': ['AssayOutputMeasurement']} })
    measured_under: Optional[str] = Field(default=None, description="""Reference (by id) to the specific ExposureCondition this output record was measured under. Links each set of response values to the concentration/treatment it corresponds to, so a dose-response series keeps each response paired with its exposure level. The referenced condition should be listed in the assay's has_exposure_condition.""", json_schema_extra = { "linkml_meta": {'domain_of': ['AssayOutputMeasurement']} })
    data_in_figure_only: Optional[bool] = Field(default=None, description="""True when the quantitative values for this output record are reported only in a figure or chart and could not be read from the text. The record then documents that the endpoint was measured and where its data lives (via an evidence item's figure_reference and article_section), without numeric values. This keeps figure-only results visible to reviewers in the workbook instead of silently dropping them.""", json_schema_extra = { "linkml_meta": {'domain_of': ['AssayOutputMeasurement']} })
    id: str = Field(default=..., description="""A unique identifier for the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Unit']} })
    name: Optional[str] = Field(default=None, description="""A human-readable name for the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Unit'], 'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A detailed description of the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing'], 'slot_uri': 'schema:description'} })


class CFTRFunctionAssay(Assay):
    """
    Assay for measuring CFTR (Cystic Fibrosis Transmembrane Conductance Regulator) function. Informs on Key Event: \"Decreased CFTR function\" in cystic fibrosis-related AOPs.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/EHS-Data-Standards/assay_microschemas',
         'slot_usage': {'has_specified_output': {'name': 'has_specified_output',
                                                 'range': 'CFTRFunctionOutput'}}})

    stimulation_agent: Optional[str] = Field(default=None, description="""Stimulation agent used (e.g., forskolin concentration).""", json_schema_extra = { "linkml_meta": {'domain_of': ['CFTRFunctionAssay']} })
    inhibitor_used: Optional[str] = Field(default=None, description="""Inhibitor used (e.g., CFTRinh-172).""", json_schema_extra = { "linkml_meta": {'domain_of': ['CFTRFunctionAssay']} })
    informs_on_key_event: Optional[KeyEvent] = Field(default=None, description="""The Key Event that this assay provides evidence for. This establishes the mechanistic connection between the assay measurements and the Adverse Outcome Pathway framework. Multiple assays can inform on the same key event, providing converging evidence.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Assay']} })
    study_subject: Optional[Union[StudySubject,ModelSystem,InVivoSubject,PopulationSubject,CellularSystem]] = Field(default=None, description="""The subject of the study — what the assay is performed on. Can be a ModelSystem (e.g., CellularSystem), an InVivoSubject, or a PopulationSubject. The type of subject determines which context slots are available.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Assay']} })
    has_exposure_condition: Optional[list[ExposureCondition]] = Field(default=None, description="""The exposure condition(s) applied to the study subject. Captures the agent, concentration, duration, and timing of exposure/treatment. Multivalued to support co-exposures or dose-response series.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Assay']} })
    follows_protocols: Optional[list[Union[Protocol,ImagingProtocol,StainingProtocol,SpirometryProtocol,MolecularAssayProtocol]]] = Field(default=None, description="""The Protocol(s) that this assay follows. Any Protocol or Protocol subclass (ImagingProtocol, StainingProtocol, SpirometryProtocol, MolecularAssayProtocol) is valid. Use this for general protocol references; assay subclasses also have typed protocol slots for domain-specific protocols.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Assay']} })
    has_specified_output: Optional[list[CFTRFunctionOutput]] = Field(default=None, description="""The measurement results produced by this assay — the specified output of a planned process (OBI). Contains the domain-specific measurement values (e.g., beat frequency, cilia length for CiliaryFunctionAssay). Multivalued: one output record per experimental condition or group, so a control group and each treatment concentration in a dose-response series each get their own record (marked with experimental_group and linked to the exposure via measured_under).""", json_schema_extra = { "linkml_meta": {'domain_of': ['Assay'], 'exact_mappings': ['OBI:0000299']} })
    assay_date: Optional[date] = Field(default=None, description="""Date when the assay was performed.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Assay']} })
    evidence: Optional[list[EvidenceItem]] = Field(default=None, description="""Evidence items backing this object's claims. Each one carries an exact quote from a cited publication.""", json_schema_extra = { "linkml_meta": {'domain_of': ['KeyEvent',
                       'KeyEventRelationship',
                       'Assay',
                       'AssayOutputMeasurement',
                       'ModelExecution'],
         'recommended': True} })
    id: str = Field(default=..., description="""A unique identifier for the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Unit']} })
    name: Optional[str] = Field(default=None, description="""A human-readable name for the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Unit'], 'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A detailed description of the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing'], 'slot_uri': 'schema:description'} })


class CFTRFunctionOutput(AssayOutputMeasurement):
    """
    Measurement results from a CFTR function assay. Contains the measured values for CFTR-mediated chloride secretion, forskolin response, and related electrophysiology measurements.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/EHS-Data-Standards/assay_microschemas'})

    cftr_chloride_secretion: Optional[QuantityValue] = Field(default=None, description="""CFTR-mediated chloride secretion in uA/cm2.""", json_schema_extra = { "linkml_meta": {'domain_of': ['CFTRFunctionOutput']} })
    cftr_forskolin_response: Optional[QuantityValue] = Field(default=None, description="""Forskolin-stimulated CFTR response.""", json_schema_extra = { "linkml_meta": {'domain_of': ['CFTRFunctionOutput']} })
    inhibitor_sensitive_current: Optional[QuantityValue] = Field(default=None, description="""Inhibitor-sensitive current measurement.""", json_schema_extra = { "linkml_meta": {'domain_of': ['CFTRFunctionOutput']} })
    cftr_specific_current: Optional[QuantityValue] = Field(default=None, description="""CFTR-specific chloride secretory current.""", json_schema_extra = { "linkml_meta": {'domain_of': ['CFTRFunctionOutput']} })
    sweat_chloride_concentration: Optional[QuantityValue] = Field(default=None, description="""Sweat chloride concentration in mEq/L (CF diagnostic).""", json_schema_extra = { "linkml_meta": {'domain_of': ['CFTRFunctionOutput']} })
    nasal_potential_difference: Optional[QuantityValue] = Field(default=None, description="""Nasal potential difference in mV.""", json_schema_extra = { "linkml_meta": {'domain_of': ['CFTRFunctionOutput']} })
    evidence: Optional[list[EvidenceItem]] = Field(default=None, description="""Evidence items backing this object's claims. Each one carries an exact quote from a cited publication.""", json_schema_extra = { "linkml_meta": {'domain_of': ['KeyEvent',
                       'KeyEventRelationship',
                       'Assay',
                       'AssayOutputMeasurement',
                       'ModelExecution'],
         'recommended': True} })
    experimental_group: Optional[ExperimentalGroupEnum] = Field(default=None, description="""The role of this output record's group in the experimental design: control, vehicle control, baseline, treated, recovery, or sham. Lets extraction distinguish the control/baseline response from the treated response so a change relative to control can be assembled downstream.""", json_schema_extra = { "linkml_meta": {'domain_of': ['AssayOutputMeasurement']} })
    measured_under: Optional[str] = Field(default=None, description="""Reference (by id) to the specific ExposureCondition this output record was measured under. Links each set of response values to the concentration/treatment it corresponds to, so a dose-response series keeps each response paired with its exposure level. The referenced condition should be listed in the assay's has_exposure_condition.""", json_schema_extra = { "linkml_meta": {'domain_of': ['AssayOutputMeasurement']} })
    data_in_figure_only: Optional[bool] = Field(default=None, description="""True when the quantitative values for this output record are reported only in a figure or chart and could not be read from the text. The record then documents that the endpoint was measured and where its data lives (via an evidence item's figure_reference and article_section), without numeric values. This keeps figure-only results visible to reviewers in the workbook instead of silently dropping them.""", json_schema_extra = { "linkml_meta": {'domain_of': ['AssayOutputMeasurement']} })
    id: str = Field(default=..., description="""A unique identifier for the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Unit']} })
    name: Optional[str] = Field(default=None, description="""A human-readable name for the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Unit'], 'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A detailed description of the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing'], 'slot_uri': 'schema:description'} })


class EGFRSignalingAssay(Assay):
    """
    Assay for measuring EGFR phosphorylation and downstream signaling. Informs on Key Event: \"EGFR activation\" in mucus hypersecretion AOPs.
    IMPORTANT: EGFR phosphorylation is the MOST SPECIFIC evidence for activation. Downstream kinase data alone is insufficient - needs phosphorylation measure OR inhibitor reversal for strong evidence. Cell type matters due to receptor location in ALI cultures.
    TIER 1 slots (critical): egfr_phosphorylation with site specification.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/EHS-Data-Standards/assay_microschemas',
         'slot_usage': {'has_specified_output': {'name': 'has_specified_output',
                                                 'range': 'EGFRSignalingOutput'}}})

    normalization_reference: Optional[str] = Field(default=None, description="""Normalization reference (beta-actin, GAPDH, total EGFR).""", json_schema_extra = { "linkml_meta": {'domain_of': ['EGFRSignalingAssay', 'GeneExpressionAssay']} })
    phosphorylation_site: Optional[str] = Field(default=None, description="""Specific phosphorylation site being measured.""", json_schema_extra = { "linkml_meta": {'domain_of': ['EGFRSignalingAssay']} })
    informs_on_key_event: Optional[KeyEvent] = Field(default=None, description="""The Key Event that this assay provides evidence for. This establishes the mechanistic connection between the assay measurements and the Adverse Outcome Pathway framework. Multiple assays can inform on the same key event, providing converging evidence.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Assay']} })
    study_subject: Optional[Union[StudySubject,ModelSystem,InVivoSubject,PopulationSubject,CellularSystem]] = Field(default=None, description="""The subject of the study — what the assay is performed on. Can be a ModelSystem (e.g., CellularSystem), an InVivoSubject, or a PopulationSubject. The type of subject determines which context slots are available.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Assay']} })
    has_exposure_condition: Optional[list[ExposureCondition]] = Field(default=None, description="""The exposure condition(s) applied to the study subject. Captures the agent, concentration, duration, and timing of exposure/treatment. Multivalued to support co-exposures or dose-response series.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Assay']} })
    follows_protocols: Optional[list[Union[Protocol,ImagingProtocol,StainingProtocol,SpirometryProtocol,MolecularAssayProtocol]]] = Field(default=None, description="""The Protocol(s) that this assay follows. Any Protocol or Protocol subclass (ImagingProtocol, StainingProtocol, SpirometryProtocol, MolecularAssayProtocol) is valid. Use this for general protocol references; assay subclasses also have typed protocol slots for domain-specific protocols.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Assay']} })
    has_specified_output: Optional[list[EGFRSignalingOutput]] = Field(default=None, description="""The measurement results produced by this assay — the specified output of a planned process (OBI). Contains the domain-specific measurement values (e.g., beat frequency, cilia length for CiliaryFunctionAssay). Multivalued: one output record per experimental condition or group, so a control group and each treatment concentration in a dose-response series each get their own record (marked with experimental_group and linked to the exposure via measured_under).""", json_schema_extra = { "linkml_meta": {'domain_of': ['Assay'], 'exact_mappings': ['OBI:0000299']} })
    assay_date: Optional[date] = Field(default=None, description="""Date when the assay was performed.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Assay']} })
    evidence: Optional[list[EvidenceItem]] = Field(default=None, description="""Evidence items backing this object's claims. Each one carries an exact quote from a cited publication.""", json_schema_extra = { "linkml_meta": {'domain_of': ['KeyEvent',
                       'KeyEventRelationship',
                       'Assay',
                       'AssayOutputMeasurement',
                       'ModelExecution'],
         'recommended': True} })
    id: str = Field(default=..., description="""A unique identifier for the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Unit']} })
    name: Optional[str] = Field(default=None, description="""A human-readable name for the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Unit'], 'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A detailed description of the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing'], 'slot_uri': 'schema:description'} })


class EGFRSignalingOutput(AssayOutputMeasurement):
    """
    Measurement results from an EGFR signaling assay. Contains the measured values for EGFR phosphorylation, total protein, and downstream kinase activation.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/EHS-Data-Standards/assay_microschemas'})

    egfr_phosphorylation_y1068: Optional[QuantityValue] = Field(default=None, description="""EGFR phosphorylation at Y1068 residue (fold change). TIER 1 - MOST SPECIFIC evidence for EGFR activation.""", json_schema_extra = { "linkml_meta": {'domain_of': ['EGFRSignalingOutput']} })
    egfr_phosphorylation_y1173: Optional[QuantityValue] = Field(default=None, description="""EGFR phosphorylation at Y1173 residue (fold change). TIER 1.""", json_schema_extra = { "linkml_meta": {'domain_of': ['EGFRSignalingOutput']} })
    total_egfr_protein: Optional[QuantityValue] = Field(default=None, description="""Total EGFR protein level (loading control). TIER 1.""", json_schema_extra = { "linkml_meta": {'domain_of': ['EGFRSignalingOutput']} })
    downstream_kinase_activation: Optional[str] = Field(default=None, description="""Activation levels of downstream kinases. TIER 2 - not specific to EGFR alone without phosphorylation data.""", json_schema_extra = { "linkml_meta": {'domain_of': ['EGFRSignalingOutput']} })
    erk_phosphorylation: Optional[QuantityValue] = Field(default=None, description="""ERK phosphorylation level. TIER 2.""", json_schema_extra = { "linkml_meta": {'domain_of': ['EGFRSignalingOutput']} })
    akt_phosphorylation: Optional[QuantityValue] = Field(default=None, description="""AKT phosphorylation level. TIER 2.""", json_schema_extra = { "linkml_meta": {'domain_of': ['EGFRSignalingOutput']} })
    pathway_biomarkers: Optional[list[str]] = Field(default=None, description="""Pathway-specific biomarker signatures. TIER 2 - relationship to outcome needs further investigation.""", json_schema_extra = { "linkml_meta": {'domain_of': ['EGFRSignalingOutput']} })
    egfr_ligand_expression: Optional[QuantityValue] = Field(default=None, description="""Expression of EGFR ligands (EGF, TGF-alpha, amphiregulin).""", json_schema_extra = { "linkml_meta": {'domain_of': ['EGFRSignalingOutput']} })
    egfr_membrane_localization: Optional[QuantityValue] = Field(default=None, description="""EGFR membrane localization percentage.""", json_schema_extra = { "linkml_meta": {'domain_of': ['EGFRSignalingOutput']} })
    evidence: Optional[list[EvidenceItem]] = Field(default=None, description="""Evidence items backing this object's claims. Each one carries an exact quote from a cited publication.""", json_schema_extra = { "linkml_meta": {'domain_of': ['KeyEvent',
                       'KeyEventRelationship',
                       'Assay',
                       'AssayOutputMeasurement',
                       'ModelExecution'],
         'recommended': True} })
    experimental_group: Optional[ExperimentalGroupEnum] = Field(default=None, description="""The role of this output record's group in the experimental design: control, vehicle control, baseline, treated, recovery, or sham. Lets extraction distinguish the control/baseline response from the treated response so a change relative to control can be assembled downstream.""", json_schema_extra = { "linkml_meta": {'domain_of': ['AssayOutputMeasurement']} })
    measured_under: Optional[str] = Field(default=None, description="""Reference (by id) to the specific ExposureCondition this output record was measured under. Links each set of response values to the concentration/treatment it corresponds to, so a dose-response series keeps each response paired with its exposure level. The referenced condition should be listed in the assay's has_exposure_condition.""", json_schema_extra = { "linkml_meta": {'domain_of': ['AssayOutputMeasurement']} })
    data_in_figure_only: Optional[bool] = Field(default=None, description="""True when the quantitative values for this output record are reported only in a figure or chart and could not be read from the text. The record then documents that the endpoint was measured and where its data lives (via an evidence item's figure_reference and article_section), without numeric values. This keeps figure-only results visible to reviewers in the workbook instead of silently dropping them.""", json_schema_extra = { "linkml_meta": {'domain_of': ['AssayOutputMeasurement']} })
    id: str = Field(default=..., description="""A unique identifier for the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Unit']} })
    name: Optional[str] = Field(default=None, description="""A human-readable name for the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Unit'], 'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A detailed description of the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing'], 'slot_uri': 'schema:description'} })


class GobletCellAssay(Assay):
    """
    Assay for measuring goblet cell populations and mucin production. Informs on Key Event: \"Goblet cell hyperplasia\" or \"Mucin hypersecretion\".
    IMPORTANT per domain feedback: Need BOTH cell counts AND mucin secretion measurements - cells may stay same but secretion changes. AB-PAS staining common for visualizing goblet cells. Some secreted mucins not tethered to goblet cells.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/EHS-Data-Standards/assay_microschemas',
         'slot_usage': {'has_specified_output': {'name': 'has_specified_output',
                                                 'range': 'GobletCellOutput'}}})

    informs_on_key_event: Optional[KeyEvent] = Field(default=None, description="""The Key Event that this assay provides evidence for. This establishes the mechanistic connection between the assay measurements and the Adverse Outcome Pathway framework. Multiple assays can inform on the same key event, providing converging evidence.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Assay']} })
    study_subject: Optional[Union[StudySubject,ModelSystem,InVivoSubject,PopulationSubject,CellularSystem]] = Field(default=None, description="""The subject of the study — what the assay is performed on. Can be a ModelSystem (e.g., CellularSystem), an InVivoSubject, or a PopulationSubject. The type of subject determines which context slots are available.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Assay']} })
    has_exposure_condition: Optional[list[ExposureCondition]] = Field(default=None, description="""The exposure condition(s) applied to the study subject. Captures the agent, concentration, duration, and timing of exposure/treatment. Multivalued to support co-exposures or dose-response series.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Assay']} })
    follows_protocols: Optional[list[Union[Protocol,ImagingProtocol,StainingProtocol,SpirometryProtocol,MolecularAssayProtocol]]] = Field(default=None, description="""The Protocol(s) that this assay follows. Any Protocol or Protocol subclass (ImagingProtocol, StainingProtocol, SpirometryProtocol, MolecularAssayProtocol) is valid. Use this for general protocol references; assay subclasses also have typed protocol slots for domain-specific protocols.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Assay']} })
    has_specified_output: Optional[list[GobletCellOutput]] = Field(default=None, description="""The measurement results produced by this assay — the specified output of a planned process (OBI). Contains the domain-specific measurement values (e.g., beat frequency, cilia length for CiliaryFunctionAssay). Multivalued: one output record per experimental condition or group, so a control group and each treatment concentration in a dose-response series each get their own record (marked with experimental_group and linked to the exposure via measured_under).""", json_schema_extra = { "linkml_meta": {'domain_of': ['Assay'], 'exact_mappings': ['OBI:0000299']} })
    assay_date: Optional[date] = Field(default=None, description="""Date when the assay was performed.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Assay']} })
    evidence: Optional[list[EvidenceItem]] = Field(default=None, description="""Evidence items backing this object's claims. Each one carries an exact quote from a cited publication.""", json_schema_extra = { "linkml_meta": {'domain_of': ['KeyEvent',
                       'KeyEventRelationship',
                       'Assay',
                       'AssayOutputMeasurement',
                       'ModelExecution'],
         'recommended': True} })
    id: str = Field(default=..., description="""A unique identifier for the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Unit']} })
    name: Optional[str] = Field(default=None, description="""A human-readable name for the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Unit'], 'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A detailed description of the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing'], 'slot_uri': 'schema:description'} })


class GobletCellOutput(AssayOutputMeasurement):
    """
    Measurement results from a goblet cell assay. Contains the measured values for goblet cell counts, mucin expression, and mucus properties.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/EHS-Data-Standards/assay_microschemas'})

    goblet_cell_count: Optional[QuantityValue] = Field(default=None, description="""Number of goblet cells (raw count). TIER 1 - want both raw and relative information.""", json_schema_extra = { "linkml_meta": {'domain_of': ['GobletCellOutput']} })
    goblet_cell_percentage: Optional[QuantityValue] = Field(default=None, description="""Percentage of goblet cells. TIER 1.""", json_schema_extra = { "linkml_meta": {'domain_of': ['GobletCellOutput']} })
    muc5ac_mrna_expression: Optional[QuantityValue] = Field(default=None, description="""MUC5AC mRNA expression level (fold change). TIER 1.""", json_schema_extra = { "linkml_meta": {'domain_of': ['GobletCellOutput']} })
    muc5ac_protein_expression: Optional[QuantityValue] = Field(default=None, description="""MUC5AC protein expression level. TIER 1.""", json_schema_extra = { "linkml_meta": {'domain_of': ['GobletCellOutput']} })
    muc5b_mrna_expression: Optional[QuantityValue] = Field(default=None, description="""MUC5B mRNA expression level (fold change). TIER 1.""", json_schema_extra = { "linkml_meta": {'domain_of': ['GobletCellOutput']} })
    muc5b_protein_expression: Optional[QuantityValue] = Field(default=None, description="""MUC5B protein expression level. TIER 1.""", json_schema_extra = { "linkml_meta": {'domain_of': ['GobletCellOutput']} })
    muc5ac_muc5b_ratio: Optional[QuantityValue] = Field(default=None, description="""MUC5AC to MUC5B ratio. TIER 1 - important for disease state.""", json_schema_extra = { "linkml_meta": {'domain_of': ['GobletCellOutput']} })
    mucin_protein_concentration: Optional[QuantityValue] = Field(default=None, description="""Total mucin protein concentration. TIER 1 - want both direct and comparative measures.""", json_schema_extra = { "linkml_meta": {'domain_of': ['GobletCellOutput']} })
    mucin_secretion_rate: Optional[QuantityValue] = Field(default=None, description="""Mucin secretion rate. TIER 1.""", json_schema_extra = { "linkml_meta": {'domain_of': ['GobletCellOutput']} })
    percent_solids: Optional[QuantityValue] = Field(default=None, description="""Percent solids in apical secretion (overall secretion). TIER 1.""", json_schema_extra = { "linkml_meta": {'domain_of': ['GobletCellOutput']} })
    goblet_to_ciliated_ratio: Optional[QuantityValue] = Field(default=None, description="""Ratio of goblet cells to ciliated cells. TIER 2 - related to transdifferentiation but not critical for outcome.""", json_schema_extra = { "linkml_meta": {'domain_of': ['GobletCellOutput']} })
    mucus_viscosity: Optional[QuantityValue] = Field(default=None, description="""Mucus viscosity in centipoise. TIER 2.""", json_schema_extra = { "linkml_meta": {'domain_of': ['GobletCellOutput']} })
    evidence: Optional[list[EvidenceItem]] = Field(default=None, description="""Evidence items backing this object's claims. Each one carries an exact quote from a cited publication.""", json_schema_extra = { "linkml_meta": {'domain_of': ['KeyEvent',
                       'KeyEventRelationship',
                       'Assay',
                       'AssayOutputMeasurement',
                       'ModelExecution'],
         'recommended': True} })
    experimental_group: Optional[ExperimentalGroupEnum] = Field(default=None, description="""The role of this output record's group in the experimental design: control, vehicle control, baseline, treated, recovery, or sham. Lets extraction distinguish the control/baseline response from the treated response so a change relative to control can be assembled downstream.""", json_schema_extra = { "linkml_meta": {'domain_of': ['AssayOutputMeasurement']} })
    measured_under: Optional[str] = Field(default=None, description="""Reference (by id) to the specific ExposureCondition this output record was measured under. Links each set of response values to the concentration/treatment it corresponds to, so a dose-response series keeps each response paired with its exposure level. The referenced condition should be listed in the assay's has_exposure_condition.""", json_schema_extra = { "linkml_meta": {'domain_of': ['AssayOutputMeasurement']} })
    data_in_figure_only: Optional[bool] = Field(default=None, description="""True when the quantitative values for this output record are reported only in a figure or chart and could not be read from the text. The record then documents that the endpoint was measured and where its data lives (via an evidence item's figure_reference and article_section), without numeric values. This keeps figure-only results visible to reviewers in the workbook instead of silently dropping them.""", json_schema_extra = { "linkml_meta": {'domain_of': ['AssayOutputMeasurement']} })
    id: str = Field(default=..., description="""A unique identifier for the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Unit']} })
    name: Optional[str] = Field(default=None, description="""A human-readable name for the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Unit'], 'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A detailed description of the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing'], 'slot_uri': 'schema:description'} })


class BALFSputumAssay(Assay):
    """
    Assay for measuring bronchoalveolar lavage fluid (BALF) or sputum composition. Informs on Key Event: \"Airway inflammation\" and provides evidence for inflammatory cell populations and cytokine levels.
    This assay is IN VIVO ONLY - requires samples from human or animal subjects.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'annotations': {'supported_contexts': {'tag': 'supported_contexts',
                                                'value': 'in_vivo_only'}},
         'from_schema': 'https://w3id.org/EHS-Data-Standards/assay_microschemas',
         'slot_usage': {'has_specified_output': {'name': 'has_specified_output',
                                                 'range': 'BALFSputumOutput'},
                        'study_subject': {'name': 'study_subject',
                                          'range': 'InVivoSubject'}}})

    target_cell_type: Optional[CellTypeReference] = Field(default=None, description="""The specific cell type that is the primary focus of this assay's analysis, when the assay examines multiple cell populations in a sample (e.g., neutrophils in a BALF differential).""", json_schema_extra = { "linkml_meta": {'bindings': [{'binds_value_of': 'id',
                       'obligation_level': 'REQUIRED',
                       'range': 'CellTypeTerm'}],
         'domain_of': ['BALFSputumAssay']} })
    informs_on_key_event: Optional[KeyEvent] = Field(default=None, description="""The Key Event that this assay provides evidence for. This establishes the mechanistic connection between the assay measurements and the Adverse Outcome Pathway framework. Multiple assays can inform on the same key event, providing converging evidence.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Assay']} })
    study_subject: Optional[InVivoSubject] = Field(default=None, description="""The subject of the study — what the assay is performed on. Can be a ModelSystem (e.g., CellularSystem), an InVivoSubject, or a PopulationSubject. The type of subject determines which context slots are available.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Assay']} })
    has_exposure_condition: Optional[list[ExposureCondition]] = Field(default=None, description="""The exposure condition(s) applied to the study subject. Captures the agent, concentration, duration, and timing of exposure/treatment. Multivalued to support co-exposures or dose-response series.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Assay']} })
    follows_protocols: Optional[list[Union[Protocol,ImagingProtocol,StainingProtocol,SpirometryProtocol,MolecularAssayProtocol]]] = Field(default=None, description="""The Protocol(s) that this assay follows. Any Protocol or Protocol subclass (ImagingProtocol, StainingProtocol, SpirometryProtocol, MolecularAssayProtocol) is valid. Use this for general protocol references; assay subclasses also have typed protocol slots for domain-specific protocols.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Assay']} })
    has_specified_output: Optional[list[BALFSputumOutput]] = Field(default=None, description="""The measurement results produced by this assay — the specified output of a planned process (OBI). Contains the domain-specific measurement values (e.g., beat frequency, cilia length for CiliaryFunctionAssay). Multivalued: one output record per experimental condition or group, so a control group and each treatment concentration in a dose-response series each get their own record (marked with experimental_group and linked to the exposure via measured_under).""", json_schema_extra = { "linkml_meta": {'domain_of': ['Assay'], 'exact_mappings': ['OBI:0000299']} })
    assay_date: Optional[date] = Field(default=None, description="""Date when the assay was performed.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Assay']} })
    evidence: Optional[list[EvidenceItem]] = Field(default=None, description="""Evidence items backing this object's claims. Each one carries an exact quote from a cited publication.""", json_schema_extra = { "linkml_meta": {'domain_of': ['KeyEvent',
                       'KeyEventRelationship',
                       'Assay',
                       'AssayOutputMeasurement',
                       'ModelExecution'],
         'recommended': True} })
    id: str = Field(default=..., description="""A unique identifier for the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Unit']} })
    name: Optional[str] = Field(default=None, description="""A human-readable name for the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Unit'], 'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A detailed description of the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing'], 'slot_uri': 'schema:description'} })


class BALFSputumOutput(AssayOutputMeasurement):
    """
    Measurement results from a BALF/sputum assay. Contains inflammatory cell differentials, cytokine concentrations, and microbiome metrics.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/EHS-Data-Standards/assay_microschemas'})

    neutrophil_percentage: Optional[QuantityValue] = Field(default=None, description="""Neutrophil percentage in BALF/sputum.""", json_schema_extra = { "linkml_meta": {'domain_of': ['BALFSputumOutput']} })
    eosinophil_percentage: Optional[QuantityValue] = Field(default=None, description="""Eosinophil percentage in BALF/sputum.""", json_schema_extra = { "linkml_meta": {'domain_of': ['BALFSputumOutput']} })
    macrophage_percentage: Optional[QuantityValue] = Field(default=None, description="""Macrophage percentage in BALF/sputum.""", json_schema_extra = { "linkml_meta": {'domain_of': ['BALFSputumOutput']} })
    lymphocyte_percentage: Optional[QuantityValue] = Field(default=None, description="""Lymphocyte percentage in BALF/sputum.""", json_schema_extra = { "linkml_meta": {'domain_of': ['BALFSputumOutput']} })
    total_cell_count: Optional[QuantityValue] = Field(default=None, description="""Total cell count in BALF/sputum.""", json_schema_extra = { "linkml_meta": {'domain_of': ['BALFSputumOutput']} })
    il6_concentration: Optional[QuantityValue] = Field(default=None, description="""IL-6 concentration.""", json_schema_extra = { "linkml_meta": {'domain_of': ['BALFSputumOutput']} })
    il8_concentration: Optional[QuantityValue] = Field(default=None, description="""IL-8 concentration.""", json_schema_extra = { "linkml_meta": {'domain_of': ['BALFSputumOutput']} })
    tnf_alpha_concentration: Optional[QuantityValue] = Field(default=None, description="""TNF-alpha concentration.""", json_schema_extra = { "linkml_meta": {'domain_of': ['BALFSputumOutput']} })
    il1_beta_concentration: Optional[QuantityValue] = Field(default=None, description="""IL-1 beta concentration.""", json_schema_extra = { "linkml_meta": {'domain_of': ['BALFSputumOutput']} })
    total_protein_concentration: Optional[QuantityValue] = Field(default=None, description="""Total protein concentration.""", json_schema_extra = { "linkml_meta": {'domain_of': ['BALFSputumOutput']} })
    alpha_diversity: Optional[QuantityValue] = Field(default=None, description="""Alpha diversity (microbiome).""", json_schema_extra = { "linkml_meta": {'domain_of': ['BALFSputumOutput']} })
    beta_diversity: Optional[QuantityValue] = Field(default=None, description="""Beta diversity (microbiome).""", json_schema_extra = { "linkml_meta": {'domain_of': ['BALFSputumOutput']} })
    bacterial_load: Optional[QuantityValue] = Field(default=None, description="""Bacterial load (16S copies or CFU).""", json_schema_extra = { "linkml_meta": {'domain_of': ['BALFSputumOutput']} })
    cell_free_dna: Optional[QuantityValue] = Field(default=None, description="""Cell-free DNA concentration.""", json_schema_extra = { "linkml_meta": {'domain_of': ['BALFSputumOutput']} })
    evidence: Optional[list[EvidenceItem]] = Field(default=None, description="""Evidence items backing this object's claims. Each one carries an exact quote from a cited publication.""", json_schema_extra = { "linkml_meta": {'domain_of': ['KeyEvent',
                       'KeyEventRelationship',
                       'Assay',
                       'AssayOutputMeasurement',
                       'ModelExecution'],
         'recommended': True} })
    experimental_group: Optional[ExperimentalGroupEnum] = Field(default=None, description="""The role of this output record's group in the experimental design: control, vehicle control, baseline, treated, recovery, or sham. Lets extraction distinguish the control/baseline response from the treated response so a change relative to control can be assembled downstream.""", json_schema_extra = { "linkml_meta": {'domain_of': ['AssayOutputMeasurement']} })
    measured_under: Optional[str] = Field(default=None, description="""Reference (by id) to the specific ExposureCondition this output record was measured under. Links each set of response values to the concentration/treatment it corresponds to, so a dose-response series keeps each response paired with its exposure level. The referenced condition should be listed in the assay's has_exposure_condition.""", json_schema_extra = { "linkml_meta": {'domain_of': ['AssayOutputMeasurement']} })
    data_in_figure_only: Optional[bool] = Field(default=None, description="""True when the quantitative values for this output record are reported only in a figure or chart and could not be read from the text. The record then documents that the endpoint was measured and where its data lives (via an evidence item's figure_reference and article_section), without numeric values. This keeps figure-only results visible to reviewers in the workbook instead of silently dropping them.""", json_schema_extra = { "linkml_meta": {'domain_of': ['AssayOutputMeasurement']} })
    id: str = Field(default=..., description="""A unique identifier for the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Unit']} })
    name: Optional[str] = Field(default=None, description="""A human-readable name for the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Unit'], 'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A detailed description of the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing'], 'slot_uri': 'schema:description'} })


class LungFunctionAssay(Assay):
    """
    Clinical assay for measuring lung function. Informs on Adverse Outcome: \"Decreased lung function\" - the composite clinical outcome.
    IMPORTANT per domain feedback: - Subject characteristics (sex, species, age, height) are critical -
      often reported as % of predicted baseline
    - Reference dataset (GLI-2012 for humans) is essential for interpretation - Hemoglobin levels pair with DLCO measurements - Recent respiratory illness affects spirometry results
    TIER 1 slots (critical): fev1, fvc, subject_characteristics, reference_dataset. This assay is IN VIVO ONLY.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'annotations': {'supported_contexts': {'tag': 'supported_contexts',
                                                'value': 'in_vivo_only'}},
         'from_schema': 'https://w3id.org/EHS-Data-Standards/assay_microschemas',
         'slot_usage': {'has_specified_output': {'name': 'has_specified_output',
                                                 'range': 'LungFunctionOutput'},
                        'study_subject': {'name': 'study_subject',
                                          'range': 'InVivoSubject'}}})

    reference_dataset: Optional[str] = Field(default=None, description="""Reference dataset for interpretation (GLI-2012 for humans). TIER 1 - essential for interpretation.""", json_schema_extra = { "linkml_meta": {'domain_of': ['LungFunctionAssay']} })
    hemoglobin_level: Optional[QuantityValue] = Field(default=None, description="""Hemoglobin level. TIER 2 - pairs with DLCO.""", json_schema_extra = { "linkml_meta": {'domain_of': ['LungFunctionAssay']} })
    recent_respiratory_illness: Optional[str] = Field(default=None, description="""Recent respiratory illness (affects spirometry). TIER 2.""", json_schema_extra = { "linkml_meta": {'domain_of': ['LungFunctionAssay']} })
    informs_on_key_event: Optional[KeyEvent] = Field(default=None, description="""The Key Event that this assay provides evidence for. This establishes the mechanistic connection between the assay measurements and the Adverse Outcome Pathway framework. Multiple assays can inform on the same key event, providing converging evidence.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Assay']} })
    study_subject: Optional[InVivoSubject] = Field(default=None, description="""The subject of the study — what the assay is performed on. Can be a ModelSystem (e.g., CellularSystem), an InVivoSubject, or a PopulationSubject. The type of subject determines which context slots are available.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Assay']} })
    has_exposure_condition: Optional[list[ExposureCondition]] = Field(default=None, description="""The exposure condition(s) applied to the study subject. Captures the agent, concentration, duration, and timing of exposure/treatment. Multivalued to support co-exposures or dose-response series.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Assay']} })
    follows_protocols: Optional[list[Union[Protocol,ImagingProtocol,StainingProtocol,SpirometryProtocol,MolecularAssayProtocol]]] = Field(default=None, description="""The Protocol(s) that this assay follows. Any Protocol or Protocol subclass (ImagingProtocol, StainingProtocol, SpirometryProtocol, MolecularAssayProtocol) is valid. Use this for general protocol references; assay subclasses also have typed protocol slots for domain-specific protocols.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Assay']} })
    has_specified_output: Optional[list[LungFunctionOutput]] = Field(default=None, description="""The measurement results produced by this assay — the specified output of a planned process (OBI). Contains the domain-specific measurement values (e.g., beat frequency, cilia length for CiliaryFunctionAssay). Multivalued: one output record per experimental condition or group, so a control group and each treatment concentration in a dose-response series each get their own record (marked with experimental_group and linked to the exposure via measured_under).""", json_schema_extra = { "linkml_meta": {'domain_of': ['Assay'], 'exact_mappings': ['OBI:0000299']} })
    assay_date: Optional[date] = Field(default=None, description="""Date when the assay was performed.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Assay']} })
    evidence: Optional[list[EvidenceItem]] = Field(default=None, description="""Evidence items backing this object's claims. Each one carries an exact quote from a cited publication.""", json_schema_extra = { "linkml_meta": {'domain_of': ['KeyEvent',
                       'KeyEventRelationship',
                       'Assay',
                       'AssayOutputMeasurement',
                       'ModelExecution'],
         'recommended': True} })
    id: str = Field(default=..., description="""A unique identifier for the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Unit']} })
    name: Optional[str] = Field(default=None, description="""A human-readable name for the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Unit'], 'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A detailed description of the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing'], 'slot_uri': 'schema:description'} })


class LungFunctionOutput(AssayOutputMeasurement):
    """
    Measurement results from a lung function assay. Contains spirometry measurements, diffusing capacity, and related clinical metrics.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/EHS-Data-Standards/assay_microschemas'})

    fev1: Optional[QuantityValue] = Field(default=None, description="""Forced expiratory volume in 1 second. TIER 1 - primary spirometry measurement.""", json_schema_extra = { "linkml_meta": {'domain_of': ['LungFunctionOutput']} })
    fvc: Optional[QuantityValue] = Field(default=None, description="""Forced vital capacity. TIER 1 - primary spirometry measurement.""", json_schema_extra = { "linkml_meta": {'domain_of': ['LungFunctionOutput']} })
    fev1_fvc_ratio: Optional[QuantityValue] = Field(default=None, description="""Ratio of FEV1 to FVC (Tiffeneau-Pinelli index). TIER 2 - can be calculated from FEV1 and FVC.""", json_schema_extra = { "linkml_meta": {'domain_of': ['LungFunctionOutput']} })
    feno: Optional[QuantityValue] = Field(default=None, description="""Fractional exhaled nitric oxide in ppb. TIER 2 - marker for airway inflammation.""", json_schema_extra = { "linkml_meta": {'domain_of': ['LungFunctionOutput']} })
    decline_rate: Optional[QuantityValue] = Field(default=None, description="""Longitudinal decline rate in mL/year. TIER 2 - useful for pre/post comparisons.""", json_schema_extra = { "linkml_meta": {'domain_of': ['LungFunctionOutput']} })
    bronchodilator_response: Optional[QuantityValue] = Field(default=None, description="""Response to bronchodilator (% change in FEV1). TIER 2 - informs reversibility.""", json_schema_extra = { "linkml_meta": {'domain_of': ['LungFunctionOutput']} })
    dlco: Optional[QuantityValue] = Field(default=None, description="""Diffusing capacity for carbon monoxide. TIER 2 - measure of fibrosis, needs hemoglobin level.""", json_schema_extra = { "linkml_meta": {'domain_of': ['LungFunctionOutput']} })
    peak_expiratory_flow: Optional[QuantityValue] = Field(default=None, description="""Peak expiratory flow. TIER 2.""", json_schema_extra = { "linkml_meta": {'domain_of': ['LungFunctionOutput']} })
    fef25_75: Optional[QuantityValue] = Field(default=None, description="""Forced expiratory flow 25-75%. TIER 3 - more variable than FEV1, FVC.""", json_schema_extra = { "linkml_meta": {'domain_of': ['LungFunctionOutput']} })
    total_lung_capacity: Optional[QuantityValue] = Field(default=None, description="""Total lung capacity. TIER 3 - requires more equipment.""", json_schema_extra = { "linkml_meta": {'domain_of': ['LungFunctionOutput']} })
    functional_residual_capacity: Optional[QuantityValue] = Field(default=None, description="""Functional residual capacity. TIER 3 - requires more equipment.""", json_schema_extra = { "linkml_meta": {'domain_of': ['LungFunctionOutput']} })
    residual_volume: Optional[QuantityValue] = Field(default=None, description="""Residual volume. TIER 3 - requires more equipment.""", json_schema_extra = { "linkml_meta": {'domain_of': ['LungFunctionOutput']} })
    lung_compliance: Optional[QuantityValue] = Field(default=None, description="""Lung compliance. TIER 3 - most often reported for animals, difficult to relate to human exposure.""", json_schema_extra = { "linkml_meta": {'domain_of': ['LungFunctionOutput']} })
    lung_elastance: Optional[QuantityValue] = Field(default=None, description="""Lung elastance. TIER 3 - most often reported for animals.""", json_schema_extra = { "linkml_meta": {'domain_of': ['LungFunctionOutput']} })
    lung_resistance: Optional[QuantityValue] = Field(default=None, description="""Lung resistance. TIER 3 - most often reported for animals.""", json_schema_extra = { "linkml_meta": {'domain_of': ['LungFunctionOutput']} })
    evidence: Optional[list[EvidenceItem]] = Field(default=None, description="""Evidence items backing this object's claims. Each one carries an exact quote from a cited publication.""", json_schema_extra = { "linkml_meta": {'domain_of': ['KeyEvent',
                       'KeyEventRelationship',
                       'Assay',
                       'AssayOutputMeasurement',
                       'ModelExecution'],
         'recommended': True} })
    experimental_group: Optional[ExperimentalGroupEnum] = Field(default=None, description="""The role of this output record's group in the experimental design: control, vehicle control, baseline, treated, recovery, or sham. Lets extraction distinguish the control/baseline response from the treated response so a change relative to control can be assembled downstream.""", json_schema_extra = { "linkml_meta": {'domain_of': ['AssayOutputMeasurement']} })
    measured_under: Optional[str] = Field(default=None, description="""Reference (by id) to the specific ExposureCondition this output record was measured under. Links each set of response values to the concentration/treatment it corresponds to, so a dose-response series keeps each response paired with its exposure level. The referenced condition should be listed in the assay's has_exposure_condition.""", json_schema_extra = { "linkml_meta": {'domain_of': ['AssayOutputMeasurement']} })
    data_in_figure_only: Optional[bool] = Field(default=None, description="""True when the quantitative values for this output record are reported only in a figure or chart and could not be read from the text. The record then documents that the endpoint was measured and where its data lives (via an evidence item's figure_reference and article_section), without numeric values. This keeps figure-only results visible to reviewers in the workbook instead of silently dropping them.""", json_schema_extra = { "linkml_meta": {'domain_of': ['AssayOutputMeasurement']} })
    id: str = Field(default=..., description="""A unique identifier for the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Unit']} })
    name: Optional[str] = Field(default=None, description="""A human-readable name for the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Unit'], 'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A detailed description of the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing'], 'slot_uri': 'schema:description'} })


class FoxJExpressionAssay(Assay):
    """
    Assay for measuring FoxJ1 expression related to ciliogenesis. Informs on Key Event: \"Altered ciliogenesis\" in respiratory AOPs. FoxJ1 is a master transcription factor for motile cilia.
    This assay is primarily IN VITRO focused.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'annotations': {'supported_contexts': {'tag': 'supported_contexts',
                                                'value': 'in_vitro_only'}},
         'from_schema': 'https://w3id.org/EHS-Data-Standards/assay_microschemas',
         'slot_usage': {'has_specified_output': {'name': 'has_specified_output',
                                                 'range': 'FoxJExpressionOutput'}}})

    informs_on_key_event: Optional[KeyEvent] = Field(default=None, description="""The Key Event that this assay provides evidence for. This establishes the mechanistic connection between the assay measurements and the Adverse Outcome Pathway framework. Multiple assays can inform on the same key event, providing converging evidence.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Assay']} })
    study_subject: Optional[Union[StudySubject,ModelSystem,InVivoSubject,PopulationSubject,CellularSystem]] = Field(default=None, description="""The subject of the study — what the assay is performed on. Can be a ModelSystem (e.g., CellularSystem), an InVivoSubject, or a PopulationSubject. The type of subject determines which context slots are available.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Assay']} })
    has_exposure_condition: Optional[list[ExposureCondition]] = Field(default=None, description="""The exposure condition(s) applied to the study subject. Captures the agent, concentration, duration, and timing of exposure/treatment. Multivalued to support co-exposures or dose-response series.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Assay']} })
    follows_protocols: Optional[list[Union[Protocol,ImagingProtocol,StainingProtocol,SpirometryProtocol,MolecularAssayProtocol]]] = Field(default=None, description="""The Protocol(s) that this assay follows. Any Protocol or Protocol subclass (ImagingProtocol, StainingProtocol, SpirometryProtocol, MolecularAssayProtocol) is valid. Use this for general protocol references; assay subclasses also have typed protocol slots for domain-specific protocols.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Assay']} })
    has_specified_output: Optional[list[FoxJExpressionOutput]] = Field(default=None, description="""The measurement results produced by this assay — the specified output of a planned process (OBI). Contains the domain-specific measurement values (e.g., beat frequency, cilia length for CiliaryFunctionAssay). Multivalued: one output record per experimental condition or group, so a control group and each treatment concentration in a dose-response series each get their own record (marked with experimental_group and linked to the exposure via measured_under).""", json_schema_extra = { "linkml_meta": {'domain_of': ['Assay'], 'exact_mappings': ['OBI:0000299']} })
    assay_date: Optional[date] = Field(default=None, description="""Date when the assay was performed.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Assay']} })
    evidence: Optional[list[EvidenceItem]] = Field(default=None, description="""Evidence items backing this object's claims. Each one carries an exact quote from a cited publication.""", json_schema_extra = { "linkml_meta": {'domain_of': ['KeyEvent',
                       'KeyEventRelationship',
                       'Assay',
                       'AssayOutputMeasurement',
                       'ModelExecution'],
         'recommended': True} })
    id: str = Field(default=..., description="""A unique identifier for the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Unit']} })
    name: Optional[str] = Field(default=None, description="""A human-readable name for the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Unit'], 'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A detailed description of the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing'], 'slot_uri': 'schema:description'} })


class FoxJExpressionOutput(AssayOutputMeasurement):
    """
    Measurement results from a FoxJ1 expression assay. Contains the measured values for FoxJ1 mRNA, protein, and cellular localization.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/EHS-Data-Standards/assay_microschemas'})

    foxj1_mrna_expression: Optional[QuantityValue] = Field(default=None, description="""FoxJ1 mRNA expression level.""", json_schema_extra = { "linkml_meta": {'domain_of': ['FoxJExpressionOutput']} })
    foxj1_protein_expression: Optional[QuantityValue] = Field(default=None, description="""FoxJ1 protein expression level.""", json_schema_extra = { "linkml_meta": {'domain_of': ['FoxJExpressionOutput']} })
    foxj1_positive_cell_percentage: Optional[QuantityValue] = Field(default=None, description="""Percentage of FoxJ1-positive cells.""", json_schema_extra = { "linkml_meta": {'domain_of': ['FoxJExpressionOutput']} })
    foxj1_nuclear_localization: Optional[QuantityValue] = Field(default=None, description="""FoxJ1 nuclear localization.""", json_schema_extra = { "linkml_meta": {'domain_of': ['FoxJExpressionOutput']} })
    evidence: Optional[list[EvidenceItem]] = Field(default=None, description="""Evidence items backing this object's claims. Each one carries an exact quote from a cited publication.""", json_schema_extra = { "linkml_meta": {'domain_of': ['KeyEvent',
                       'KeyEventRelationship',
                       'Assay',
                       'AssayOutputMeasurement',
                       'ModelExecution'],
         'recommended': True} })
    experimental_group: Optional[ExperimentalGroupEnum] = Field(default=None, description="""The role of this output record's group in the experimental design: control, vehicle control, baseline, treated, recovery, or sham. Lets extraction distinguish the control/baseline response from the treated response so a change relative to control can be assembled downstream.""", json_schema_extra = { "linkml_meta": {'domain_of': ['AssayOutputMeasurement']} })
    measured_under: Optional[str] = Field(default=None, description="""Reference (by id) to the specific ExposureCondition this output record was measured under. Links each set of response values to the concentration/treatment it corresponds to, so a dose-response series keeps each response paired with its exposure level. The referenced condition should be listed in the assay's has_exposure_condition.""", json_schema_extra = { "linkml_meta": {'domain_of': ['AssayOutputMeasurement']} })
    data_in_figure_only: Optional[bool] = Field(default=None, description="""True when the quantitative values for this output record are reported only in a figure or chart and could not be read from the text. The record then documents that the endpoint was measured and where its data lives (via an evidence item's figure_reference and article_section), without numeric values. This keeps figure-only results visible to reviewers in the workbook instead of silently dropping them.""", json_schema_extra = { "linkml_meta": {'domain_of': ['AssayOutputMeasurement']} })
    id: str = Field(default=..., description="""A unique identifier for the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Unit']} })
    name: Optional[str] = Field(default=None, description="""A human-readable name for the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Unit'], 'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A detailed description of the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing'], 'slot_uri': 'schema:description'} })


class GeneExpressionAssay(Assay):
    """
    General assay for gene expression measurements. Renamed from TranscriptionFactorExpressionMeasurement per domain feedback - gene expression is more commonly the primary output.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'annotations': {'supported_contexts': {'tag': 'supported_contexts',
                                                'value': 'in_vitro_only'}},
         'from_schema': 'https://w3id.org/EHS-Data-Standards/assay_microschemas',
         'slot_usage': {'has_specified_output': {'name': 'has_specified_output',
                                                 'range': 'GeneExpressionOutput'}}})

    target_gene: Optional[str] = Field(default=None, description="""Target gene being measured.""", json_schema_extra = { "linkml_meta": {'domain_of': ['GeneExpressionAssay']} })
    gene_expression_method: Optional[str] = Field(default=None, description="""Method used for gene expression (qRT-PCR, RNA-seq, etc.).""", json_schema_extra = { "linkml_meta": {'domain_of': ['GeneExpressionAssay']} })
    normalization_reference: Optional[str] = Field(default=None, description="""Normalization reference (beta-actin, GAPDH, total EGFR).""", json_schema_extra = { "linkml_meta": {'domain_of': ['EGFRSignalingAssay', 'GeneExpressionAssay']} })
    informs_on_key_event: Optional[KeyEvent] = Field(default=None, description="""The Key Event that this assay provides evidence for. This establishes the mechanistic connection between the assay measurements and the Adverse Outcome Pathway framework. Multiple assays can inform on the same key event, providing converging evidence.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Assay']} })
    study_subject: Optional[Union[StudySubject,ModelSystem,InVivoSubject,PopulationSubject,CellularSystem]] = Field(default=None, description="""The subject of the study — what the assay is performed on. Can be a ModelSystem (e.g., CellularSystem), an InVivoSubject, or a PopulationSubject. The type of subject determines which context slots are available.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Assay']} })
    has_exposure_condition: Optional[list[ExposureCondition]] = Field(default=None, description="""The exposure condition(s) applied to the study subject. Captures the agent, concentration, duration, and timing of exposure/treatment. Multivalued to support co-exposures or dose-response series.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Assay']} })
    follows_protocols: Optional[list[Union[Protocol,ImagingProtocol,StainingProtocol,SpirometryProtocol,MolecularAssayProtocol]]] = Field(default=None, description="""The Protocol(s) that this assay follows. Any Protocol or Protocol subclass (ImagingProtocol, StainingProtocol, SpirometryProtocol, MolecularAssayProtocol) is valid. Use this for general protocol references; assay subclasses also have typed protocol slots for domain-specific protocols.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Assay']} })
    has_specified_output: Optional[list[GeneExpressionOutput]] = Field(default=None, description="""The measurement results produced by this assay — the specified output of a planned process (OBI). Contains the domain-specific measurement values (e.g., beat frequency, cilia length for CiliaryFunctionAssay). Multivalued: one output record per experimental condition or group, so a control group and each treatment concentration in a dose-response series each get their own record (marked with experimental_group and linked to the exposure via measured_under).""", json_schema_extra = { "linkml_meta": {'domain_of': ['Assay'], 'exact_mappings': ['OBI:0000299']} })
    assay_date: Optional[date] = Field(default=None, description="""Date when the assay was performed.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Assay']} })
    evidence: Optional[list[EvidenceItem]] = Field(default=None, description="""Evidence items backing this object's claims. Each one carries an exact quote from a cited publication.""", json_schema_extra = { "linkml_meta": {'domain_of': ['KeyEvent',
                       'KeyEventRelationship',
                       'Assay',
                       'AssayOutputMeasurement',
                       'ModelExecution'],
         'recommended': True} })
    id: str = Field(default=..., description="""A unique identifier for the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Unit']} })
    name: Optional[str] = Field(default=None, description="""A human-readable name for the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Unit'], 'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A detailed description of the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing'], 'slot_uri': 'schema:description'} })


class GeneExpressionOutput(AssayOutputMeasurement):
    """
    Measurement results from a gene expression assay. Contains the measured values for mRNA level, protein level, and positive cell percentage.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/EHS-Data-Standards/assay_microschemas'})

    mrna_level: Optional[QuantityValue] = Field(default=None, description="""mRNA expression level.""", json_schema_extra = { "linkml_meta": {'domain_of': ['GeneExpressionOutput']} })
    protein_level: Optional[QuantityValue] = Field(default=None, description="""Protein expression level.""", json_schema_extra = { "linkml_meta": {'domain_of': ['GeneExpressionOutput']} })
    percentage_positive_cells: Optional[QuantityValue] = Field(default=None, description="""Percentage of positive cells (IHC, flow cytometry).""", json_schema_extra = { "linkml_meta": {'domain_of': ['GeneExpressionOutput']} })
    evidence: Optional[list[EvidenceItem]] = Field(default=None, description="""Evidence items backing this object's claims. Each one carries an exact quote from a cited publication.""", json_schema_extra = { "linkml_meta": {'domain_of': ['KeyEvent',
                       'KeyEventRelationship',
                       'Assay',
                       'AssayOutputMeasurement',
                       'ModelExecution'],
         'recommended': True} })
    experimental_group: Optional[ExperimentalGroupEnum] = Field(default=None, description="""The role of this output record's group in the experimental design: control, vehicle control, baseline, treated, recovery, or sham. Lets extraction distinguish the control/baseline response from the treated response so a change relative to control can be assembled downstream.""", json_schema_extra = { "linkml_meta": {'domain_of': ['AssayOutputMeasurement']} })
    measured_under: Optional[str] = Field(default=None, description="""Reference (by id) to the specific ExposureCondition this output record was measured under. Links each set of response values to the concentration/treatment it corresponds to, so a dose-response series keeps each response paired with its exposure level. The referenced condition should be listed in the assay's has_exposure_condition.""", json_schema_extra = { "linkml_meta": {'domain_of': ['AssayOutputMeasurement']} })
    data_in_figure_only: Optional[bool] = Field(default=None, description="""True when the quantitative values for this output record are reported only in a figure or chart and could not be read from the text. The record then documents that the endpoint was measured and where its data lives (via an evidence item's figure_reference and article_section), without numeric values. This keeps figure-only results visible to reviewers in the workbook instead of silently dropping them.""", json_schema_extra = { "linkml_meta": {'domain_of': ['AssayOutputMeasurement']} })
    id: str = Field(default=..., description="""A unique identifier for the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Unit']} })
    name: Optional[str] = Field(default=None, description="""A human-readable name for the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Unit'], 'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A detailed description of the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing'], 'slot_uri': 'schema:description'} })


class ComputationalModel(NamedThing):
    """
    A mathematical or computational model as a tool: MPPD, HTTK, a reverse-dosimetry calculation. Defined once per tool (and version), then referenced by every ModelExecution that runs it. The version matters because a modeled value's meaning depends on it; the default_parameters list records the values the tool silently assumes, so that \"default settings were used\" in a paper can be resolved to actual numbers without a literature hunt.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'aliases': ['mathematical model', 'math model', 'simulation model'],
         'from_schema': 'https://w3id.org/EHS-Data-Standards/dosimetry'})

    model_type: Optional[ModelTypeEnum] = Field(default=None, description="""Working-group vocabulary (Bell, Dec 2026): a mathematical model is a calculation or workflow used to compute a concentration or dose (MPPD, HTTK); a computational model is a program that generates a parameter value (OPERA, EPI Suite).""", json_schema_extra = { "linkml_meta": {'domain_of': ['ComputationalModel']} })
    model_version: Optional[str] = Field(default=None, description="""The exact version of the model/software used. Part of a modeled value's meaning: defaults and algorithms change between versions.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ComputationalModel']} })
    model_citation: Optional[str] = Field(default=None, description="""Citation or URL for the model: paper, software distribution, or manual.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ComputationalModel']} })
    default_parameters: Optional[list[ModelParameter]] = Field(default=None, description="""The values this model (version) assumes when the user supplies nothing - the resolution of \"default settings were used\".""", json_schema_extra = { "linkml_meta": {'domain_of': ['ComputationalModel']} })
    id: str = Field(default=..., description="""A unique identifier for the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Unit']} })
    name: Optional[str] = Field(default=None, description="""A human-readable name for the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Unit'], 'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A detailed description of the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing'], 'slot_uri': 'schema:description'} })


class ModelExecution(NamedThing):
    """
    One run of a ComputationalModel: the record that makes a calculated dose value reusable. Takes a study subject and an exposure condition as input; yields dose outputs and/or a translated exposure condition and subject (e.g., the human-equivalent exposure for a rat study). Carries the run's parameters (each with a provenance label saying whether it was reported, measured, assumed, a model default, inferred, or a constant) and its stated assumptions. Forward and reverse dosimetry are different applications of the same model, so direction belongs here, in the run's name/description, not in the model. Not an Assay (it measures nothing, and not every run informs a key event) and not a Protocol (assays follow protocols) - but an assay may use one.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'aliases': ['model run',
                     'model application',
                     'dosimetry calculation',
                     'simulation'],
         'from_schema': 'https://w3id.org/EHS-Data-Standards/dosimetry'})

    uses_model: Optional[str] = Field(default=None, description="""The ComputationalModel (and thereby version) this run executed.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ModelExecution']} })
    input_study_subject: Optional[Union[StudySubject,ModelSystem,InVivoSubject,PopulationSubject,CellularSystem]] = Field(default=None, description="""The subject context the run started from (e.g., the rat strain whose exposure is being translated).""", json_schema_extra = { "linkml_meta": {'domain_of': ['ModelExecution']} })
    input_exposure_condition: Optional[DosimetryExposureCondition] = Field(default=None, description="""The exposure condition the run started from - typically extracted from a study.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ModelExecution']} })
    output_study_subject: Optional[Union[StudySubject,ModelSystem,InVivoSubject,PopulationSubject,CellularSystem]] = Field(default=None, description="""The subject context the run translated INTO (e.g., a reference human), when the run performs cross-context translation.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ModelExecution']} })
    output_exposure_condition: Optional[DosimetryExposureCondition] = Field(default=None, description="""The translated exposure condition the run produced (e.g., the human-equivalent exposure), when the output is an exposure rather than (or in addition to) a dose.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ModelExecution']} })
    model_parameters: Optional[list[ModelParameter]] = Field(default=None, description="""The input values this run used, each with its provenance label.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ModelExecution']} })
    model_assumptions: Optional[list[ModelAssumption]] = Field(default=None, description="""The non-numeric assumptions behind this run.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ModelExecution']} })
    dose_outputs: Optional[list[DoseMeasurement]] = Field(default=None, description="""The dose quantities this run produced.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ModelExecution']} })
    evidence: Optional[list[EvidenceItem]] = Field(default=None, description="""Evidence items backing this object's claims. Each one carries an exact quote from a cited publication.""", json_schema_extra = { "linkml_meta": {'domain_of': ['KeyEvent',
                       'KeyEventRelationship',
                       'Assay',
                       'AssayOutputMeasurement',
                       'ModelExecution'],
         'recommended': True} })
    id: str = Field(default=..., description="""A unique identifier for the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Unit']} })
    name: Optional[str] = Field(default=None, description="""A human-readable name for the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Unit'], 'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A detailed description of the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing'], 'slot_uri': 'schema:description'} })


class ModelParameter(ConfiguredBaseModel):
    """
    One input value a model run used, with the provenance label that the working group agreed matters most: was this value reported in the source, directly measured, calculated, assumed, a model default, inferred, a constant, or a reference value? sensitivity_rank lets subject-matter experts flag the parameters that move the output most, so extraction effort goes where it changes conclusions.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/EHS-Data-Standards/dosimetry'})

    parameter_name: Optional[str] = Field(default=None, description="""The parameter's name, preferably as the model's own documentation spells it (MPPD v2.0 Appendix D names for MPPD).""", json_schema_extra = { "linkml_meta": {'domain_of': ['ModelParameter']} })
    parameter_value: Optional[QuantityValue] = Field(default=None, description="""The value used, with its unit.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ModelParameter']} })
    value_provenance: Optional[ValueProvenanceEnum] = Field(default=None, description="""Where this value came from - the label that decides whether a number can be trusted for reuse.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ModelParameter']} })
    provenance_source: Optional[str] = Field(default=None, description="""Pointer to where the value was obtained: \"Table 3\", \"MPPD v3.04 default\", \"ICRP 1994 reference values\".""", json_schema_extra = { "linkml_meta": {'domain_of': ['ModelParameter']} })
    sensitivity_rank: Optional[int] = Field(default=None, description="""Optional expert flag: rank 1 means this parameter moves the model output most. Lets SMEs prioritize which fields must be captured.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ModelParameter']} })


class ModelAssumption(ConfiguredBaseModel):
    """
    One stated (or reconstructed) assumption behind a model run that is not a single numeric parameter: \"subjects are obligate nasal breathers\", \"steady-state ventilation\", \"spherical particles\". Never apply the negative - an unmentioned value is recorded as a ModelParameter with value_provenance MODEL_DEFAULT or INFERRED, not silently promoted to an assumption here.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/EHS-Data-Standards/dosimetry'})

    assumption_statement: Optional[str] = Field(default=None, description="""The assumption, stated plainly.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ModelAssumption']} })
    assumption_basis: Optional[str] = Field(default=None, description="""Whether the source stated the assumption or it was reconstructed, and from where.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ModelAssumption']} })


class DoseMeasurement(ConfiguredBaseModel):
    """
    One dose quantity a model run produced (or a paper reported). dose_quantity_type names WHICH dose this is - inhaled, deposited, retained, or delivered - because those four are different numbers with different meanings. respiratory_region and normalization_basis qualify where and per-what the dose applies.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/EHS-Data-Standards/dosimetry'})

    dose_quantity_type: Optional[DoseQuantityEnum] = Field(default=None, description="""Which named dose quantity this value represents.""", json_schema_extra = { "linkml_meta": {'domain_of': ['DoseMeasurement']} })
    dose_value: Optional[QuantityValue] = Field(default=None, description="""The dose value, with unit (and variability when reported).""", json_schema_extra = { "linkml_meta": {'domain_of': ['DoseMeasurement']} })
    respiratory_region: Optional[str] = Field(default=None, description="""The respiratory region the dose applies to, e.g. \"head/extrathoracic\", \"tracheobronchial\", \"pulmonary/alveolar\", \"total\". Free text in the mockup; an enum or ontology binding (UBERON) is a working-group decision.""", json_schema_extra = { "linkml_meta": {'domain_of': ['DoseMeasurement']} })
    normalization_basis: Optional[str] = Field(default=None, description="""What the dose is normalized per, when it is: \"per cm2 epithelial surface\", \"per gram lung tissue\", \"per kg body weight\".""", json_schema_extra = { "linkml_meta": {'domain_of': ['DoseMeasurement']} })
    dose_time_point: Optional[QuantityValue] = Field(default=None, description="""When the dose applies, relative to exposure start (e.g. end of a 6-hour exposure; 24 h post-exposure).""", json_schema_extra = { "linkml_meta": {'domain_of': ['DoseMeasurement']} })


class DosimetryExposureCondition(ExposureCondition):
    """
    An ExposureCondition extended with the inhalation fields that OECD TG 412/413 and GD 39 section 6.2 require and MPPD consumes, grouped per Jarabek (Dec 2026) as \"test atmosphere generation and characterization\" plus \"exposure regimen\". Includes the three sampling fields identified as gaps by Ceger (Dec 2026): sampling frequency, duration, and efficiency. Everything inherited from ExposureCondition (agent, concentration, duration, timing) keeps its existing meaning.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/EHS-Data-Standards/dosimetry'})

    exposure_generation_method: Optional[str] = Field(default=None, description="""How the test atmosphere was produced (GD 39: generator type and output stability): nebulizer, dust feeder, ambient-air concentrator. Predicts plausible particle-size ranges even when MMAD is missing.""", json_schema_extra = { "linkml_meta": {'domain_of': ['DosimetryExposureCondition']} })
    exposure_system_type: Optional[str] = Field(default=None, description="""The apparatus that delivered the exposure: chamber make/type, concentrator, instillation.""", json_schema_extra = { "linkml_meta": {'domain_of': ['DosimetryExposureCondition']} })
    exposure_configuration: Optional[ExposureConfigurationEnum] = Field(default=None, description="""How the subject met the atmosphere. GD 39 recommends nose-only for aerosols; whole-body raises the breathing-zone question.""", json_schema_extra = { "linkml_meta": {'domain_of': ['DosimetryExposureCondition']} })
    concentration_metric: Optional[ConcentrationMetricEnum] = Field(default=None, description="""The basis of the reported concentration (GD 39 section 6.2): the same atmosphere has different numbers on a mass, number, or surface-area basis.""", json_schema_extra = { "linkml_meta": {'domain_of': ['DosimetryExposureCondition']} })
    concentration_measurement_method: Optional[ConcentrationMeasurementMethodEnum] = Field(default=None, description="""Whether the reported concentration is nominal (mass fed in divided by airflow) or analytically measured, and how. TG 412 requires actual (analytical or gravimetric) concentration sampled each exposure.""", json_schema_extra = { "linkml_meta": {'domain_of': ['DosimetryExposureCondition']} })
    concentration_measurement_location: Optional[str] = Field(default=None, description="""Where in the system the concentration was sampled (chamber port, breathing zone, manifold). GD 39: sample from the animals' breathing zone.""", json_schema_extra = { "linkml_meta": {'domain_of': ['DosimetryExposureCondition']} })
    breathing_zone_concentration: Optional[QuantityValue] = Field(default=None, description="""The concentration actually available for inhalation at the breathing zone, when reported separately from the chamber concentration.""", json_schema_extra = { "linkml_meta": {'domain_of': ['DosimetryExposureCondition']} })
    mmad: Optional[QuantityValue] = Field(default=None, description="""Mass median aerodynamic diameter of the test atmosphere particles. TG 412 target 1-3 um, measured by cascade impactor, reported with GSD. Record a number-count-derived diameter here only with the method noted in concentration_measurement_method or evidence - the working group flags the two as not automatically interchangeable.""", json_schema_extra = { "linkml_meta": {'domain_of': ['DosimetryExposureCondition']} })
    gsd: Optional[float] = Field(default=None, description="""Geometric standard deviation of the particle size distribution, reported with MMAD.""", json_schema_extra = { "linkml_meta": {'domain_of': ['DosimetryExposureCondition']} })
    particle_density: Optional[QuantityValue] = Field(default=None, description="""Particle density; converts between aerodynamic and physical diameter. MPPD defaults to 1 g/cm3 when absent.""", json_schema_extra = { "linkml_meta": {'domain_of': ['DosimetryExposureCondition']} })
    particle_hygroscopicity: Optional[str] = Field(default=None, description="""Hygroscopic behavior / soluble fraction relevant to size growth in the airway (GD 39): hygroscopic growth changes deposition size.""", json_schema_extra = { "linkml_meta": {'domain_of': ['DosimetryExposureCondition']} })
    sampling_frequency: Optional[str] = Field(default=None, description="""How often the atmosphere was sampled during exposure (e.g. one integrated filter per exposure; every 30 minutes).""", json_schema_extra = { "linkml_meta": {'domain_of': ['DosimetryExposureCondition']} })
    sampling_duration: Optional[QuantityValue] = Field(default=None, description="""How long each sample integrated over.""", json_schema_extra = { "linkml_meta": {'domain_of': ['DosimetryExposureCondition']} })
    sampling_efficiency: Optional[str] = Field(default=None, description="""Collection efficiency and cut-points of the sampling train (e.g. \"Teflon filters, 99.7% for particles > 0.3 um\"), so losses and unsampled fractions are judgeable.""", json_schema_extra = { "linkml_meta": {'domain_of': ['DosimetryExposureCondition']} })
    exposure_hours_per_day: Optional[QuantityValue] = Field(default=None, description="""Hours of exposure per day (TG 412 standard is 6 h/day).""", json_schema_extra = { "linkml_meta": {'domain_of': ['DosimetryExposureCondition']} })
    exposure_days_per_week: Optional[QuantityValue] = Field(default=None, description="""Days of exposure per week (TG 412 standard is 5 d/wk).""", json_schema_extra = { "linkml_meta": {'domain_of': ['DosimetryExposureCondition']} })
    exposure_total_duration: Optional[QuantityValue] = Field(default=None, description="""Total length of the exposure period (TG 412: 28 days; TG 413: 90 days). Distinct from the inherited exposure_duration, which existing SOMA data uses for a single continuous application.""", json_schema_extra = { "linkml_meta": {'domain_of': ['DosimetryExposureCondition']} })
    post_exposure_period: Optional[QuantityValue] = Field(default=None, description="""Observation or recovery window after the last exposure, before measurement.""", json_schema_extra = { "linkml_meta": {'domain_of': ['DosimetryExposureCondition']} })
    exposure_agent: Optional[ChemicalEntityReference] = Field(default=None, description="""The chemical, biological, or environmental agent used for exposure or treatment. Reference to a CHEBI or ECTO ontology term.""", json_schema_extra = { "linkml_meta": {'bindings': [{'binds_value_of': 'id',
                       'obligation_level': 'REQUIRED',
                       'range': 'ChemicalEntityTerm'}],
         'domain_of': ['ExposureCondition']} })
    exposure_concentration: Optional[QuantityValue] = Field(default=None, description="""Concentration of the exposure agent applied.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ExposureCondition']} })
    exposure_duration: Optional[QuantityValue] = Field(default=None, description="""Duration of exposure or treatment.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ExposureCondition']} })
    timing_post_exposure: Optional[QuantityValue] = Field(default=None, description="""Time after exposure when the measurement was taken. Used to capture the temporal relationship between exposure and assay readout.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ExposureCondition']} })
    id: str = Field(default=..., description="""A unique identifier for the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Unit']} })
    name: Optional[str] = Field(default=None, description="""A human-readable name for the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Unit'], 'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A detailed description of the entity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing'], 'slot_uri': 'schema:description'} })


class Container(ConfiguredBaseModel):
    """
    Root container for outcomes research data. Organized around ASSAYS that inform on Key Events in Adverse Outcome Pathways (AOPs).
    The schema is assay-centric: each assay class contains named slots for its specific measurements, with an explicit connection to the Key Event it informs via the informs_on_key_event slot.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/EHS-Data-Standards/soma', 'tree_root': True})

    source_publication: Optional[PublicationReference] = Field(default=None, description="""The publication this data was extracted from.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Container']} })
    key_events: Optional[list[KeyEvent]] = Field(default=None, description="""The key events in this AOP (intermediate events between MIE and AO).""", json_schema_extra = { "linkml_meta": {'domain_of': ['AdverseOutcomePathway', 'Container']} })
    key_event_relationships: Optional[list[KeyEventRelationship]] = Field(default=None, description="""The key event relationships connecting events in this AOP.""", json_schema_extra = { "linkml_meta": {'domain_of': ['AdverseOutcomePathway', 'Container']} })
    adverse_outcomes: Optional[list[AdverseOutcome]] = Field(default=None, description="""Adverse outcomes described in this container. Listing outcomes at the container level makes them a first-class entry point: each outcome names its upstream Key Events, and assays reference those Key Events via informs_on_key_event, closing the Outcome - Key Event - Assay traversal in both directions.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Container']} })
    adverse_outcome_pathways: Optional[list[AdverseOutcomePathway]] = Field(default=None, description="""Collection of Adverse Outcome Pathways. AOPs describe sequences of causally linked events from molecular initiating events to adverse outcomes.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Container']} })
    response_comparisons: Optional[list[ResponseComparison]] = Field(default=None, description="""Collection of analysis-layer records comparing treated responses to control/baseline responses. Kept separate from the extracted assay data: each comparison references the control and treated output records and states the kind, direction, and size of the change with its uncertainty.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Container']} })
    ciliary_function_assays: Optional[list[CiliaryFunctionAssay]] = Field(default=None, description="""Collection of ciliary function assays. Informs on Key Event: \"Decreased ciliary function\". Contains named slots for beat frequency, active area, cilia length, etc.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Container']} })
    asl_assays: Optional[list[ASLAssay]] = Field(default=None, description="""Collection of airway surface liquid assays. Informs on Key Event: \"Decreased ASL height\" or \"Altered airway hydration\".""", json_schema_extra = { "linkml_meta": {'domain_of': ['Container']} })
    mcc_assays: Optional[list[MucociliaryClearanceAssay]] = Field(default=None, description="""Collection of mucociliary clearance assays. Informs on Key Event: \"Impaired mucociliary clearance\".""", json_schema_extra = { "linkml_meta": {'domain_of': ['Container']} })
    oxidative_stress_assays: Optional[list[OxidativeStressAssay]] = Field(default=None, description="""Collection of oxidative stress assays. Informs on Key Event: \"Increased oxidative stress\" - often a Molecular Initiating Event.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Container']} })
    cftr_assays: Optional[list[CFTRFunctionAssay]] = Field(default=None, description="""Collection of CFTR function assays. Informs on Key Event: \"Decreased CFTR function\".""", json_schema_extra = { "linkml_meta": {'domain_of': ['Container']} })
    egfr_signaling_assays: Optional[list[EGFRSignalingAssay]] = Field(default=None, description="""Collection of EGFR signaling assays. Informs on Key Event: \"EGFR activation\". Note: EGFR phosphorylation is the most specific evidence for activation.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Container']} })
    goblet_cell_assays: Optional[list[GobletCellAssay]] = Field(default=None, description="""Collection of goblet cell and mucin assays. Informs on Key Event: \"Goblet cell hyperplasia\" or \"Mucin hypersecretion\". Combined from previous GobletCellMeasurement and MucinProductionMeasurement.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Container']} })
    balf_sputum_assays: Optional[list[BALFSputumAssay]] = Field(default=None, description="""Collection of BALF and sputum assays. In vivo only. Informs on Key Event: \"Airway inflammation\".""", json_schema_extra = { "linkml_meta": {'domain_of': ['Container']} })
    lung_function_assays: Optional[list[LungFunctionAssay]] = Field(default=None, description="""Collection of lung function assays. In vivo only. Informs on Adverse Outcome: \"Decreased lung function\" - the composite clinical outcome.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Container']} })
    foxj_assays: Optional[list[FoxJExpressionAssay]] = Field(default=None, description="""Collection of FoxJ1/ciliogenesis assays. Informs on Key Event: \"Altered ciliogenesis\".""", json_schema_extra = { "linkml_meta": {'domain_of': ['Container']} })
    gene_expression_assays: Optional[list[GeneExpressionAssay]] = Field(default=None, description="""Collection of gene expression assays. Generic assay for gene/protein expression measurements.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Container']} })
    computational_models: Optional[list[ComputationalModel]] = Field(default=None, description="""Collection of computational/mathematical models referenced by model executions in this container.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Container']} })
    model_executions: Optional[list[ModelExecution]] = Field(default=None, description="""Collection of model runs: dosimetry calculations and other input-to-output translations, each with parameters, assumptions, and outputs.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Container']} })
    protocols: Optional[list[Union[Protocol,ImagingProtocol,StainingProtocol,SpirometryProtocol,MolecularAssayProtocol]]] = Field(default=None, description="""Collection of protocols. Contains Tier 2/3 procedural details important for reproducibility.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Container']} })


# Model rebuild
# see https://pydantic-docs.helpmanual.io/usage/models/#rebuilding-a-model
EvidenceItem.model_rebuild()
PublicationReference.model_rebuild()
NamedThing.model_rebuild()
KeyEvent.model_rebuild()
KeyEventRelationship.model_rebuild()
AdverseOutcome.model_rebuild()
AdverseOutcomePathway.model_rebuild()
MolecularInitiatingEvent.model_rebuild()
Assay.model_rebuild()
AssayOutputMeasurement.model_rebuild()
StudySubject.model_rebuild()
ModelSystem.model_rebuild()
InVivoSubject.model_rebuild()
PopulationSubject.model_rebuild()
Protocol.model_rebuild()
ImagingProtocol.model_rebuild()
StainingProtocol.model_rebuild()
SpirometryProtocol.model_rebuild()
MolecularAssayProtocol.model_rebuild()
QuantityValue.model_rebuild()
Variability.model_rebuild()
Unit.model_rebuild()
CellTypeReference.model_rebuild()
SpeciesReference.model_rebuild()
ChemicalEntityReference.model_rebuild()
AnatomicalEntityReference.model_rebuild()
ExposureCondition.model_rebuild()
ResponseComparison.model_rebuild()
CellularSystem.model_rebuild()
CellLine.model_rebuild()
CellCultureConditions.model_rebuild()
CellCultureMedium.model_rebuild()
MediumSupplement.model_rebuild()
QuantityRange.model_rebuild()
CiliaryFunctionAssay.model_rebuild()
CiliaryFunctionOutput.model_rebuild()
ASLAssay.model_rebuild()
ASLOutput.model_rebuild()
MucociliaryClearanceAssay.model_rebuild()
MucociliaryClearanceOutput.model_rebuild()
OxidativeStressAssay.model_rebuild()
OxidativeStressOutput.model_rebuild()
CFTRFunctionAssay.model_rebuild()
CFTRFunctionOutput.model_rebuild()
EGFRSignalingAssay.model_rebuild()
EGFRSignalingOutput.model_rebuild()
GobletCellAssay.model_rebuild()
GobletCellOutput.model_rebuild()
BALFSputumAssay.model_rebuild()
BALFSputumOutput.model_rebuild()
LungFunctionAssay.model_rebuild()
LungFunctionOutput.model_rebuild()
FoxJExpressionAssay.model_rebuild()
FoxJExpressionOutput.model_rebuild()
GeneExpressionAssay.model_rebuild()
GeneExpressionOutput.model_rebuild()
ComputationalModel.model_rebuild()
ModelExecution.model_rebuild()
ModelParameter.model_rebuild()
ModelAssumption.model_rebuild()
DoseMeasurement.model_rebuild()
DosimetryExposureCondition.model_rebuild()
Container.model_rebuild()
