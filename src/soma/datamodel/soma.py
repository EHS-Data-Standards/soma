# Auto generated from soma.yaml by pythongen.py version: 0.0.1
# Schema: soma
#
# id: https://w3id.org/EHS-Data-Standards/soma
# description: A LinkML data model for representing biological assays, measurements, and experimental protocols in the context of outcomes research. The schema is centered around ASSAYS that inform on Key Events in Adverse Outcome Pathways (AOPs), with named slots for specific measurements.
#   This is the main entry point that imports the AOP framework, assay base schema, and domain-specific assay microschemas.
# license: MIT

import dataclasses
import re
from dataclasses import dataclass
from datetime import (
    date,
    datetime,
    time
)
from typing import (
    Any,
    ClassVar,
    Dict,
    List,
    Optional,
    Union
)

from jsonasobj2 import (
    JsonObj,
    as_dict
)
from linkml_runtime.linkml_model.meta import (
    EnumDefinition,
    PermissibleValue,
    PvFormulaOptions
)
from linkml_runtime.utils.curienamespace import CurieNamespace
from linkml_runtime.utils.enumerations import EnumDefinitionImpl
from linkml_runtime.utils.formatutils import (
    camelcase,
    sfx,
    underscore
)
from linkml_runtime.utils.metamodelcore import (
    bnode,
    empty_dict,
    empty_list
)
from linkml_runtime.utils.slot import Slot
from linkml_runtime.utils.yamlutils import (
    YAMLRoot,
    extended_float,
    extended_int,
    extended_str
)
from rdflib import (
    Namespace,
    URIRef
)

from linkml_runtime.linkml_model.types import Boolean, Date, Float, Integer, String, Uriorcurie
from linkml_runtime.utils.metamodelcore import Bool, URIorCURIE, XSDDate

metamodel_version = "1.12.0"
version = None

# Namespaces
CHEBI = CurieNamespace('CHEBI', 'http://purl.obolibrary.org/obo/CHEBI_')
CL = CurieNamespace('CL', 'http://purl.obolibrary.org/obo/CL_')
CLO = CurieNamespace('CLO', 'http://purl.obolibrary.org/obo/CLO_')
DOI = CurieNamespace('DOI', 'https://doi.org/')
ECTO = CurieNamespace('ECTO', 'http://purl.obolibrary.org/obo/ECTO_')
EFO = CurieNamespace('EFO', 'http://www.ebi.ac.uk/efo/EFO_')
ENVO = CurieNamespace('ENVO', 'http://purl.obolibrary.org/obo/ENVO_')
GO = CurieNamespace('GO', 'http://purl.obolibrary.org/obo/GO_')
HP = CurieNamespace('HP', 'http://purl.obolibrary.org/obo/HP_')
IAO = CurieNamespace('IAO', 'http://purl.obolibrary.org/obo/IAO_')
NCBITAXON = CurieNamespace('NCBITaxon', 'http://purl.obolibrary.org/obo/NCBITaxon_')
OBI = CurieNamespace('OBI', 'http://purl.obolibrary.org/obo/OBI_')
PATO = CurieNamespace('PATO', 'http://purl.obolibrary.org/obo/PATO_')
PMID = CurieNamespace('PMID', 'http://www.ncbi.nlm.nih.gov/pubmed/')
QUDT = CurieNamespace('QUDT', 'http://qudt.org/vocab/unit/')
STATO = CurieNamespace('STATO', 'http://purl.obolibrary.org/obo/STATO_')
UBERON = CurieNamespace('UBERON', 'http://purl.obolibrary.org/obo/UBERON_')
UCUM = CurieNamespace('UCUM', 'http://unitsofmeasure.org/')
UO = CurieNamespace('UO', 'http://purl.obolibrary.org/obo/UO_')
AOP_FRAMEWORK = CurieNamespace('aop_framework', 'https://w3id.org/EHS-Data-Standards/aop_framework/')
ASSAY_BASE = CurieNamespace('assay_base', 'https://w3id.org/EHS-Data-Standards/assay_base/')
ASSAY_MICROSCHEMAS = CurieNamespace('assay_microschemas', 'https://w3id.org/EHS-Data-Standards/assay_microschemas/')
BIOLINK = CurieNamespace('biolink', 'https://w3id.org/biolink/')
DCTERMS = CurieNamespace('dcterms', 'http://purl.org/dc/terms/')
DOSIMETRY = CurieNamespace('dosimetry', 'https://w3id.org/EHS-Data-Standards/dosimetry/')
EVIDENCE = CurieNamespace('evidence', 'https://w3id.org/EHS-Data-Standards/evidence/')
LINKML = CurieNamespace('linkml', 'https://w3id.org/linkml/')
OWG = CurieNamespace('owg', 'https://w3id.org/EHS-Data-Standards/soma/')
SCHEMA = CurieNamespace('schema', 'http://schema.org/')
SOMA = CurieNamespace('soma', 'https://w3id.org/EHS-Data-Standards/soma/')
XSD = CurieNamespace('xsd', 'http://www.w3.org/2001/XMLSchema#')
DEFAULT_ = SOMA


# Types
class PMID(str):
    """ A PubMed identifier written as a CURIE, e.g. "PMID:12345678". """
    type_class_uri = XSD["string"]
    type_class_curie = "xsd:string"
    type_name = "PMID"
    type_model_uri = SOMA.PMID


# Class references
class NamedThingId(URIorCURIE):
    pass


class KeyEventId(NamedThingId):
    pass


class KeyEventRelationshipId(NamedThingId):
    pass


class AdverseOutcomeId(KeyEventId):
    pass


class AdverseOutcomePathwayId(NamedThingId):
    pass


class MolecularInitiatingEventId(KeyEventId):
    pass


class AssayId(NamedThingId):
    pass


class AssayOutputMeasurementId(NamedThingId):
    pass


class StudySubjectId(NamedThingId):
    pass


class ModelSystemId(StudySubjectId):
    pass


class InVivoSubjectId(StudySubjectId):
    pass


class PopulationSubjectId(StudySubjectId):
    pass


class ProtocolId(NamedThingId):
    pass


class ImagingProtocolId(ProtocolId):
    pass


class StainingProtocolId(ProtocolId):
    pass


class SpirometryProtocolId(ProtocolId):
    pass


class MolecularAssayProtocolId(ProtocolId):
    pass


class UnitId(URIorCURIE):
    pass


class CellTypeReferenceId(NamedThingId):
    pass


class SpeciesReferenceId(NamedThingId):
    pass


class ChemicalEntityReferenceId(NamedThingId):
    pass


class AnatomicalEntityReferenceId(NamedThingId):
    pass


class ExposureConditionId(NamedThingId):
    pass


class ResponseComparisonId(NamedThingId):
    pass


class CellularSystemId(ModelSystemId):
    pass


class CellLineId(NamedThingId):
    pass


class CellCultureConditionsId(NamedThingId):
    pass


class CellCultureMediumId(NamedThingId):
    pass


class MediumSupplementId(NamedThingId):
    pass


class CiliaryFunctionAssayId(AssayId):
    pass


class CiliaryFunctionOutputId(AssayOutputMeasurementId):
    pass


class ASLAssayId(AssayId):
    pass


class ASLOutputId(AssayOutputMeasurementId):
    pass


class MucociliaryClearanceAssayId(AssayId):
    pass


class MucociliaryClearanceOutputId(AssayOutputMeasurementId):
    pass


class OxidativeStressAssayId(AssayId):
    pass


class OxidativeStressOutputId(AssayOutputMeasurementId):
    pass


class CFTRFunctionAssayId(AssayId):
    pass


class CFTRFunctionOutputId(AssayOutputMeasurementId):
    pass


class EGFRSignalingAssayId(AssayId):
    pass


class EGFRSignalingOutputId(AssayOutputMeasurementId):
    pass


class GobletCellAssayId(AssayId):
    pass


class GobletCellOutputId(AssayOutputMeasurementId):
    pass


class BALFSputumAssayId(AssayId):
    pass


class BALFSputumOutputId(AssayOutputMeasurementId):
    pass


class LungFunctionAssayId(AssayId):
    pass


class LungFunctionOutputId(AssayOutputMeasurementId):
    pass


class FoxJExpressionAssayId(AssayId):
    pass


class FoxJExpressionOutputId(AssayOutputMeasurementId):
    pass


class GeneExpressionAssayId(AssayId):
    pass


class GeneExpressionOutputId(AssayOutputMeasurementId):
    pass


class ComputationalModelId(NamedThingId):
    pass


class ModelExecutionId(NamedThingId):
    pass


class DosimetryExposureConditionId(ExposureConditionId):
    pass


@dataclass(repr=False)
class Container(YAMLRoot):
    """
    Root container for outcomes research data. Organized around ASSAYS that inform on Key Events in Adverse Outcome
    Pathways (AOPs).
    The schema is assay-centric: each assay class contains named slots for its specific measurements, with an explicit
    connection to the Key Event it informs via the informs_on_key_event slot.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = SOMA["Container"]
    class_class_curie: ClassVar[str] = "soma:Container"
    class_name: ClassVar[str] = "Container"
    class_model_uri: ClassVar[URIRef] = SOMA.Container

    source_publication: Optional[Union[dict, "PublicationReference"]] = None
    key_events: Optional[Union[dict[Union[str, KeyEventId], Union[dict, "KeyEvent"]], list[Union[dict, "KeyEvent"]]]] = empty_dict()
    key_event_relationships: Optional[Union[dict[Union[str, KeyEventRelationshipId], Union[dict, "KeyEventRelationship"]], list[Union[dict, "KeyEventRelationship"]]]] = empty_dict()
    adverse_outcomes: Optional[Union[dict[Union[str, AdverseOutcomeId], Union[dict, "AdverseOutcome"]], list[Union[dict, "AdverseOutcome"]]]] = empty_dict()
    adverse_outcome_pathways: Optional[Union[dict[Union[str, AdverseOutcomePathwayId], Union[dict, "AdverseOutcomePathway"]], list[Union[dict, "AdverseOutcomePathway"]]]] = empty_dict()
    response_comparisons: Optional[Union[dict[Union[str, ResponseComparisonId], Union[dict, "ResponseComparison"]], list[Union[dict, "ResponseComparison"]]]] = empty_dict()
    ciliary_function_assays: Optional[Union[dict[Union[str, CiliaryFunctionAssayId], Union[dict, "CiliaryFunctionAssay"]], list[Union[dict, "CiliaryFunctionAssay"]]]] = empty_dict()
    asl_assays: Optional[Union[dict[Union[str, ASLAssayId], Union[dict, "ASLAssay"]], list[Union[dict, "ASLAssay"]]]] = empty_dict()
    mcc_assays: Optional[Union[dict[Union[str, MucociliaryClearanceAssayId], Union[dict, "MucociliaryClearanceAssay"]], list[Union[dict, "MucociliaryClearanceAssay"]]]] = empty_dict()
    oxidative_stress_assays: Optional[Union[dict[Union[str, OxidativeStressAssayId], Union[dict, "OxidativeStressAssay"]], list[Union[dict, "OxidativeStressAssay"]]]] = empty_dict()
    cftr_assays: Optional[Union[dict[Union[str, CFTRFunctionAssayId], Union[dict, "CFTRFunctionAssay"]], list[Union[dict, "CFTRFunctionAssay"]]]] = empty_dict()
    egfr_signaling_assays: Optional[Union[dict[Union[str, EGFRSignalingAssayId], Union[dict, "EGFRSignalingAssay"]], list[Union[dict, "EGFRSignalingAssay"]]]] = empty_dict()
    goblet_cell_assays: Optional[Union[dict[Union[str, GobletCellAssayId], Union[dict, "GobletCellAssay"]], list[Union[dict, "GobletCellAssay"]]]] = empty_dict()
    balf_sputum_assays: Optional[Union[dict[Union[str, BALFSputumAssayId], Union[dict, "BALFSputumAssay"]], list[Union[dict, "BALFSputumAssay"]]]] = empty_dict()
    lung_function_assays: Optional[Union[dict[Union[str, LungFunctionAssayId], Union[dict, "LungFunctionAssay"]], list[Union[dict, "LungFunctionAssay"]]]] = empty_dict()
    foxj_assays: Optional[Union[dict[Union[str, FoxJExpressionAssayId], Union[dict, "FoxJExpressionAssay"]], list[Union[dict, "FoxJExpressionAssay"]]]] = empty_dict()
    gene_expression_assays: Optional[Union[dict[Union[str, GeneExpressionAssayId], Union[dict, "GeneExpressionAssay"]], list[Union[dict, "GeneExpressionAssay"]]]] = empty_dict()
    computational_models: Optional[Union[dict[Union[str, ComputationalModelId], Union[dict, "ComputationalModel"]], list[Union[dict, "ComputationalModel"]]]] = empty_dict()
    model_executions: Optional[Union[dict[Union[str, ModelExecutionId], Union[dict, "ModelExecution"]], list[Union[dict, "ModelExecution"]]]] = empty_dict()
    protocols: Optional[Union[dict[Union[str, ProtocolId], Union[dict, "Protocol"]], list[Union[dict, "Protocol"]]]] = empty_dict()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.source_publication is not None and not isinstance(self.source_publication, PublicationReference):
            self.source_publication = PublicationReference(**as_dict(self.source_publication))

        self._normalize_inlined_as_list(slot_name="key_events", slot_type=KeyEvent, key_name="id", keyed=True)

        self._normalize_inlined_as_list(slot_name="key_event_relationships", slot_type=KeyEventRelationship, key_name="id", keyed=True)

        self._normalize_inlined_as_list(slot_name="adverse_outcomes", slot_type=AdverseOutcome, key_name="id", keyed=True)

        self._normalize_inlined_as_list(slot_name="adverse_outcome_pathways", slot_type=AdverseOutcomePathway, key_name="id", keyed=True)

        self._normalize_inlined_as_list(slot_name="response_comparisons", slot_type=ResponseComparison, key_name="id", keyed=True)

        self._normalize_inlined_as_list(slot_name="ciliary_function_assays", slot_type=CiliaryFunctionAssay, key_name="id", keyed=True)

        self._normalize_inlined_as_list(slot_name="asl_assays", slot_type=ASLAssay, key_name="id", keyed=True)

        self._normalize_inlined_as_list(slot_name="mcc_assays", slot_type=MucociliaryClearanceAssay, key_name="id", keyed=True)

        self._normalize_inlined_as_list(slot_name="oxidative_stress_assays", slot_type=OxidativeStressAssay, key_name="id", keyed=True)

        self._normalize_inlined_as_list(slot_name="cftr_assays", slot_type=CFTRFunctionAssay, key_name="id", keyed=True)

        self._normalize_inlined_as_list(slot_name="egfr_signaling_assays", slot_type=EGFRSignalingAssay, key_name="id", keyed=True)

        self._normalize_inlined_as_list(slot_name="goblet_cell_assays", slot_type=GobletCellAssay, key_name="id", keyed=True)

        self._normalize_inlined_as_list(slot_name="balf_sputum_assays", slot_type=BALFSputumAssay, key_name="id", keyed=True)

        self._normalize_inlined_as_list(slot_name="lung_function_assays", slot_type=LungFunctionAssay, key_name="id", keyed=True)

        self._normalize_inlined_as_list(slot_name="foxj_assays", slot_type=FoxJExpressionAssay, key_name="id", keyed=True)

        self._normalize_inlined_as_list(slot_name="gene_expression_assays", slot_type=GeneExpressionAssay, key_name="id", keyed=True)

        self._normalize_inlined_as_list(slot_name="computational_models", slot_type=ComputationalModel, key_name="id", keyed=True)

        self._normalize_inlined_as_list(slot_name="model_executions", slot_type=ModelExecution, key_name="id", keyed=True)

        self._normalize_inlined_as_list(slot_name="protocols", slot_type=Protocol, key_name="id", keyed=True)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class EvidenceItem(YAMLRoot):
    """
    One piece of evidence for a claim: which publication it comes from, an exact quote from that publication, whether
    the quote supports or refutes the claim, and what kind of study produced it.
    It also records where in the paper the supporting data sits: article_section says which section the quote was
    taken from (a dose quoted from Methods storage boilerplate is much weaker provenance than one quoted from
    Results), and figure_reference names the figure or table that reports the underlying data, so a reviewer can find
    values the extraction could not read out of a chart or image.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = EVIDENCE["EvidenceItem"]
    class_class_curie: ClassVar[str] = "evidence:EvidenceItem"
    class_name: ClassVar[str] = "EvidenceItem"
    class_model_uri: ClassVar[URIRef] = SOMA.EvidenceItem

    reference: Optional[str] = None
    reference_title: Optional[str] = None
    supports: Optional[Union[str, "EvidenceItemSupportEnum"]] = None
    evidence_source: Optional[Union[str, "EvidenceSourceEnum"]] = None
    snippet: Optional[str] = None
    explanation: Optional[str] = None
    article_section: Optional[Union[str, "ArticleSectionEnum"]] = None
    figure_reference: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.reference is not None and not isinstance(self.reference, str):
            self.reference = str(self.reference)

        if self.reference_title is not None and not isinstance(self.reference_title, str):
            self.reference_title = str(self.reference_title)

        if self.supports is not None and not isinstance(self.supports, EvidenceItemSupportEnum):
            self.supports = EvidenceItemSupportEnum(self.supports)

        if self.evidence_source is not None and not isinstance(self.evidence_source, EvidenceSourceEnum):
            self.evidence_source = EvidenceSourceEnum(self.evidence_source)

        if self.snippet is not None and not isinstance(self.snippet, str):
            self.snippet = str(self.snippet)

        if self.explanation is not None and not isinstance(self.explanation, str):
            self.explanation = str(self.explanation)

        if self.article_section is not None and not isinstance(self.article_section, ArticleSectionEnum):
            self.article_section = ArticleSectionEnum(self.article_section)

        if self.figure_reference is not None and not isinstance(self.figure_reference, str):
            self.figure_reference = str(self.figure_reference)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class PublicationReference(YAMLRoot):
    """
    The publication a data file was extracted from. Every Container names its source paper here, so each kb/ file is
    traceable to one publication.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = EVIDENCE["PublicationReference"]
    class_class_curie: ClassVar[str] = "evidence:PublicationReference"
    class_name: ClassVar[str] = "PublicationReference"
    class_model_uri: ClassVar[URIRef] = SOMA.PublicationReference

    reference: Optional[str] = None
    reference_title: Optional[str] = None
    doi: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.reference is not None and not isinstance(self.reference, str):
            self.reference = str(self.reference)

        if self.reference_title is not None and not isinstance(self.reference_title, str):
            self.reference_title = str(self.reference_title)

        if self.doi is not None and not isinstance(self.doi, str):
            self.doi = str(self.doi)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class NamedThing(YAMLRoot):
    """
    A generic entity with an identifier, name, and optional description. The single root class for everything named in
    the schema: first-class records (assays, study subjects, protocols, key events) as well as descriptive value
    objects such as exposure conditions, cell lines, and the *Reference classes that point to external ontology terms.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = AOP_FRAMEWORK["NamedThing"]
    class_class_curie: ClassVar[str] = "aop_framework:NamedThing"
    class_name: ClassVar[str] = "NamedThing"
    class_model_uri: ClassVar[URIRef] = SOMA.NamedThing

    id: Union[str, NamedThingId] = None
    name: Optional[str] = None
    description: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, NamedThingId):
            self.id = NamedThingId(self.id)

        if self.name is not None and not isinstance(self.name, str):
            self.name = str(self.name)

        if self.description is not None and not isinstance(self.description, str):
            self.description = str(self.description)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class KeyEvent(NamedThing):
    """
    A measurable change in biological state that is a step in an Adverse Outcome Pathway. Key Events reflect the
    measurable and essential biological perturbations that provide evidence for progression leading to a specific
    adverse outcome. Key events can be Molecular Initiating Events (MIEs), intermediate Key Events, or Adverse
    Outcomes at the organism/population level.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = ECTO["1000000"]
    class_class_curie: ClassVar[str] = "ECTO:1000000"
    class_name: ClassVar[str] = "KeyEvent"
    class_model_uri: ClassVar[URIRef] = SOMA.KeyEvent

    id: Union[str, KeyEventId] = None
    biological_process: Optional[Union[str, URIorCURIE]] = None
    biological_object: Optional[str] = None
    biological_action: Optional[Union[str, "BiologicalActionEnum"]] = None
    level_of_biological_organization: Optional[Union[str, "BiologicalOrganizationLevelEnum"]] = None
    occurs_in_cell_type: Optional[Union[str, URIorCURIE]] = None
    occurs_in_anatomy: Optional[Union[str, URIorCURIE]] = None
    aopwiki_id: Optional[str] = None
    upstream_key_events: Optional[Union[dict[Union[str, KeyEventId], Union[dict, "KeyEvent"]], list[Union[dict, "KeyEvent"]]]] = empty_dict()
    downstream_key_events: Optional[Union[dict[Union[str, KeyEventId], Union[dict, "KeyEvent"]], list[Union[dict, "KeyEvent"]]]] = empty_dict()
    evidence: Optional[Union[Union[dict, EvidenceItem], list[Union[dict, EvidenceItem]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, KeyEventId):
            self.id = KeyEventId(self.id)

        if self.biological_process is not None and not isinstance(self.biological_process, URIorCURIE):
            self.biological_process = URIorCURIE(self.biological_process)

        if self.biological_object is not None and not isinstance(self.biological_object, str):
            self.biological_object = str(self.biological_object)

        if self.biological_action is not None and not isinstance(self.biological_action, BiologicalActionEnum):
            self.biological_action = BiologicalActionEnum(self.biological_action)

        if self.level_of_biological_organization is not None and not isinstance(self.level_of_biological_organization, BiologicalOrganizationLevelEnum):
            self.level_of_biological_organization = BiologicalOrganizationLevelEnum(self.level_of_biological_organization)

        if self.occurs_in_cell_type is not None and not isinstance(self.occurs_in_cell_type, URIorCURIE):
            self.occurs_in_cell_type = URIorCURIE(self.occurs_in_cell_type)

        if self.occurs_in_anatomy is not None and not isinstance(self.occurs_in_anatomy, URIorCURIE):
            self.occurs_in_anatomy = URIorCURIE(self.occurs_in_anatomy)

        if self.aopwiki_id is not None and not isinstance(self.aopwiki_id, str):
            self.aopwiki_id = str(self.aopwiki_id)

        self._normalize_inlined_as_list(slot_name="upstream_key_events", slot_type=KeyEvent, key_name="id", keyed=True)

        self._normalize_inlined_as_list(slot_name="downstream_key_events", slot_type=KeyEvent, key_name="id", keyed=True)

        if not isinstance(self.evidence, list):
            self.evidence = [self.evidence] if self.evidence is not None else []
        self.evidence = [v if isinstance(v, EvidenceItem) else EvidenceItem(**as_dict(v)) for v in self.evidence]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class KeyEventRelationship(NamedThing):
    """
    A directional relationship between two key events in an AOP. Represents the causal linkage between an upstream
    event and a downstream event with supporting evidence.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = AOP_FRAMEWORK["KeyEventRelationship"]
    class_class_curie: ClassVar[str] = "aop_framework:KeyEventRelationship"
    class_name: ClassVar[str] = "KeyEventRelationship"
    class_model_uri: ClassVar[URIRef] = SOMA.KeyEventRelationship

    id: Union[str, KeyEventRelationshipId] = None
    upstream_event: Optional[Union[dict, KeyEvent]] = None
    downstream_event: Optional[Union[dict, KeyEvent]] = None
    relationship_type: Optional[str] = None
    evidence_support: Optional[Union[str, "EvidenceSupportEnum"]] = None
    quantitative_understanding: Optional[Union[str, "QuantitativeUnderstandingEnum"]] = None
    evidence: Optional[Union[Union[dict, EvidenceItem], list[Union[dict, EvidenceItem]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, KeyEventRelationshipId):
            self.id = KeyEventRelationshipId(self.id)

        if self.upstream_event is not None and not isinstance(self.upstream_event, KeyEvent):
            self.upstream_event = KeyEvent(**as_dict(self.upstream_event))

        if self.downstream_event is not None and not isinstance(self.downstream_event, KeyEvent):
            self.downstream_event = KeyEvent(**as_dict(self.downstream_event))

        if self.relationship_type is not None and not isinstance(self.relationship_type, str):
            self.relationship_type = str(self.relationship_type)

        if self.evidence_support is not None and not isinstance(self.evidence_support, EvidenceSupportEnum):
            self.evidence_support = EvidenceSupportEnum(self.evidence_support)

        if self.quantitative_understanding is not None and not isinstance(self.quantitative_understanding, QuantitativeUnderstandingEnum):
            self.quantitative_understanding = QuantitativeUnderstandingEnum(self.quantitative_understanding)

        if not isinstance(self.evidence, list):
            self.evidence = [self.evidence] if self.evidence is not None else []
        self.evidence = [v if isinstance(v, EvidenceItem) else EvidenceItem(**as_dict(v)) for v in self.evidence]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class AdverseOutcome(KeyEvent):
    """
    A specialized type of Key Event that represents the apical endpoint of an Adverse Outcome Pathway. The outcome may
    be defined at the individual or population level, and is relevant to biomedical, clinical, regulatory, or
    ecological applications. Because an adverse outcome is itself a Key Event, it inherits upstream_key_events:
    starting from an outcome, the upstream Key Events can be walked to find every assay that informs them (via each
    assay's informs_on_key_event), answering "what data is relevant to this outcome?" without requiring a curated AOP
    record.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = AOP_FRAMEWORK["AdverseOutcome"]
    class_class_curie: ClassVar[str] = "aop_framework:AdverseOutcome"
    class_name: ClassVar[str] = "AdverseOutcome"
    class_model_uri: ClassVar[URIRef] = SOMA.AdverseOutcome

    id: Union[str, AdverseOutcomeId] = None
    outcome_level: Optional[Union[str, "OutcomeLevelEnum"]] = None
    outcome_term: Optional[Union[str, URIorCURIE]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, AdverseOutcomeId):
            self.id = AdverseOutcomeId(self.id)

        if self.outcome_level is not None and not isinstance(self.outcome_level, OutcomeLevelEnum):
            self.outcome_level = OutcomeLevelEnum(self.outcome_level)

        if self.outcome_term is not None and not isinstance(self.outcome_term, URIorCURIE):
            self.outcome_term = URIorCURIE(self.outcome_term)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class AdverseOutcomePathway(NamedThing):
    """
    A sequence of causally linked events at different levels of biological organization that lead from a molecular
    initiating event through intermediate key events to an adverse health outcome. AOPs provide a structured framework
    for organizing mechanistic evidence.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = AOP_FRAMEWORK["AdverseOutcomePathway"]
    class_class_curie: ClassVar[str] = "aop_framework:AdverseOutcomePathway"
    class_name: ClassVar[str] = "AdverseOutcomePathway"
    class_model_uri: ClassVar[URIRef] = SOMA.AdverseOutcomePathway

    id: Union[str, AdverseOutcomePathwayId] = None
    aopwiki_id: Optional[str] = None
    molecular_initiating_event: Optional[Union[dict, "MolecularInitiatingEvent"]] = None
    key_events: Optional[Union[dict[Union[str, KeyEventId], Union[dict, KeyEvent]], list[Union[dict, KeyEvent]]]] = empty_dict()
    key_event_relationships: Optional[Union[dict[Union[str, KeyEventRelationshipId], Union[dict, KeyEventRelationship]], list[Union[dict, KeyEventRelationship]]]] = empty_dict()
    adverse_outcome: Optional[Union[dict, AdverseOutcome]] = None
    stressors: Optional[Union[str, list[str]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, AdverseOutcomePathwayId):
            self.id = AdverseOutcomePathwayId(self.id)

        if self.aopwiki_id is not None and not isinstance(self.aopwiki_id, str):
            self.aopwiki_id = str(self.aopwiki_id)

        if self.molecular_initiating_event is not None and not isinstance(self.molecular_initiating_event, MolecularInitiatingEvent):
            self.molecular_initiating_event = MolecularInitiatingEvent(**as_dict(self.molecular_initiating_event))

        self._normalize_inlined_as_list(slot_name="key_events", slot_type=KeyEvent, key_name="id", keyed=True)

        self._normalize_inlined_as_list(slot_name="key_event_relationships", slot_type=KeyEventRelationship, key_name="id", keyed=True)

        if self.adverse_outcome is not None and not isinstance(self.adverse_outcome, AdverseOutcome):
            self.adverse_outcome = AdverseOutcome(**as_dict(self.adverse_outcome))

        if not isinstance(self.stressors, list):
            self.stressors = [self.stressors] if self.stressors is not None else []
        self.stressors = [v if isinstance(v, str) else str(v) for v in self.stressors]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class MolecularInitiatingEvent(KeyEvent):
    """
    The initial molecular-level perturbation that starts an Adverse Outcome Pathway. The MIE is the direct interaction
    between a stressor and a biological target (e.g., receptor binding, enzyme inhibition).
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = AOP_FRAMEWORK["MolecularInitiatingEvent"]
    class_class_curie: ClassVar[str] = "aop_framework:MolecularInitiatingEvent"
    class_name: ClassVar[str] = "MolecularInitiatingEvent"
    class_model_uri: ClassVar[URIRef] = SOMA.MolecularInitiatingEvent

    id: Union[str, MolecularInitiatingEventId] = None
    target_molecule: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, MolecularInitiatingEventId):
            self.id = MolecularInitiatingEventId(self.id)

        if self.target_molecule is not None and not isinstance(self.target_molecule, str):
            self.target_molecule = str(self.target_molecule)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Assay(NamedThing):
    """
    A planned process with the objective to produce information about biological state relevant to a Key Event in an
    Adverse Outcome Pathway. Assays are organized by the functional domain they assess (e.g., ciliary function,
    oxidative stress), and each domain-specific assay class contains named slots for the specific measurements it can
    produce. Assays inform on key events and contain the measurement data as named slots.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = OBI["0000070"]
    class_class_curie: ClassVar[str] = "OBI:0000070"
    class_name: ClassVar[str] = "Assay"
    class_model_uri: ClassVar[URIRef] = SOMA.Assay

    id: Union[str, AssayId] = None
    informs_on_key_event: Optional[Union[dict, KeyEvent]] = None
    study_subject: Optional[Union[dict, "StudySubject"]] = None
    has_exposure_condition: Optional[Union[dict[Union[str, ExposureConditionId], Union[dict, "ExposureCondition"]], list[Union[dict, "ExposureCondition"]]]] = empty_dict()
    follows_protocols: Optional[Union[dict[Union[str, ProtocolId], Union[dict, "Protocol"]], list[Union[dict, "Protocol"]]]] = empty_dict()
    has_specified_output: Optional[Union[dict[Union[str, AssayOutputMeasurementId], Union[dict, "AssayOutputMeasurement"]], list[Union[dict, "AssayOutputMeasurement"]]]] = empty_dict()
    assay_date: Optional[Union[str, XSDDate]] = None
    evidence: Optional[Union[Union[dict, EvidenceItem], list[Union[dict, EvidenceItem]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.informs_on_key_event is not None and not isinstance(self.informs_on_key_event, KeyEvent):
            self.informs_on_key_event = KeyEvent(**as_dict(self.informs_on_key_event))

        if self.study_subject is not None and not isinstance(self.study_subject, StudySubject):
            self.study_subject = StudySubject(**as_dict(self.study_subject))

        self._normalize_inlined_as_list(slot_name="has_exposure_condition", slot_type=ExposureCondition, key_name="id", keyed=True)

        self._normalize_inlined_as_list(slot_name="follows_protocols", slot_type=Protocol, key_name="id", keyed=True)

        self._normalize_inlined_as_list(slot_name="has_specified_output", slot_type=AssayOutputMeasurement, key_name="id", keyed=True)

        if self.assay_date is not None and not isinstance(self.assay_date, XSDDate):
            self.assay_date = XSDDate(self.assay_date)

        if not isinstance(self.evidence, list):
            self.evidence = [self.evidence] if self.evidence is not None else []
        self.evidence = [v if isinstance(v, EvidenceItem) else EvidenceItem(**as_dict(v)) for v in self.evidence]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class AssayOutputMeasurement(NamedThing):
    """
    The measurement results produced by an assay. The specified output of a planned process. Each domain-specific
    assay class has a corresponding AssayOutputMeasurement subclass containing the named measurement slots for that
    assay type. This class represents the "output" in the Input/Process/Output model: what was measured and what
    values were obtained.
    One AssayOutputMeasurement record represents the results for ONE experimental condition or group. When a study
    reports a control group and one or more treated groups (or a dose-response series), each group gets its own output
    record, marked with experimental_group and linked to the specific exposure condition via measured_under.
    When a paper reports a result only as a chart or image (a bar graph, a stained section) and no exact number
    appears in the text, still create the output record: set data_in_figure_only, leave the numeric measurement slots
    empty, and attach an evidence item whose figure_reference names the figure, so the endpoint and its location are
    captured even though the value is not.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = ASSAY_BASE["AssayOutputMeasurement"]
    class_class_curie: ClassVar[str] = "assay_base:AssayOutputMeasurement"
    class_name: ClassVar[str] = "AssayOutputMeasurement"
    class_model_uri: ClassVar[URIRef] = SOMA.AssayOutputMeasurement

    id: Union[str, AssayOutputMeasurementId] = None
    evidence: Optional[Union[Union[dict, EvidenceItem], list[Union[dict, EvidenceItem]]]] = empty_list()
    experimental_group: Optional[Union[str, "ExperimentalGroupEnum"]] = None
    measured_under: Optional[Union[str, ExposureConditionId]] = None
    data_in_figure_only: Optional[Union[bool, Bool]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if not isinstance(self.evidence, list):
            self.evidence = [self.evidence] if self.evidence is not None else []
        self.evidence = [v if isinstance(v, EvidenceItem) else EvidenceItem(**as_dict(v)) for v in self.evidence]

        if self.experimental_group is not None and not isinstance(self.experimental_group, ExperimentalGroupEnum):
            self.experimental_group = ExperimentalGroupEnum(self.experimental_group)

        if self.measured_under is not None and not isinstance(self.measured_under, ExposureConditionId):
            self.measured_under = ExposureConditionId(self.measured_under)

        if self.data_in_figure_only is not None and not isinstance(self.data_in_figure_only, Bool):
            self.data_in_figure_only = Bool(self.data_in_figure_only)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class StudySubject(NamedThing):
    """
    The subject of a study — what the assay is performed on. Subclasses capture different experimental contexts (model
    systems, living subjects, populations) with context-appropriate slots. The type of subject determines which slots
    are available, replacing the old mixin pattern.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = ASSAY_BASE["StudySubject"]
    class_class_curie: ClassVar[str] = "assay_base:StudySubject"
    class_name: ClassVar[str] = "StudySubject"
    class_model_uri: ClassVar[URIRef] = SOMA.StudySubject

    id: Union[str, StudySubjectId] = None
    subject_type: Optional[str] = None
    species: Optional[Union[dict, "SpeciesReference"]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, StudySubjectId):
            self.id = StudySubjectId(self.id)

        self.subject_type = str(self.class_name)

        if self.species is not None and not isinstance(self.species, SpeciesReference):
            self.species = SpeciesReference(**as_dict(self.species))

        super().__post_init__(**kwargs)


    def __new__(cls, *args, **kwargs):

        type_designator = "subject_type"
        if not type_designator in kwargs:
            return super().__new__(cls,*args,**kwargs)
        else:
            type_designator_value = kwargs[type_designator]
            target_cls = cls._class_for("class_name", type_designator_value)


            if target_cls is None:
                raise ValueError(f"Wrong type designator value: class {cls.__name__} "
                                 f"has no subclass with ['class_name']='{kwargs[type_designator]}'")
            return super().__new__(target_cls,*args,**kwargs)



@dataclass(repr=False)
class ModelSystem(StudySubject):
    """
    An in vitro or ex vivo model system used to study biological processes. Parent class for cell-based and other
    model systems.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = ASSAY_BASE["ModelSystem"]
    class_class_curie: ClassVar[str] = "assay_base:ModelSystem"
    class_name: ClassVar[str] = "ModelSystem"
    class_model_uri: ClassVar[URIRef] = SOMA.ModelSystem

    id: Union[str, ModelSystemId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, ModelSystemId):
            self.id = ModelSystemId(self.id)

        super().__post_init__(**kwargs)
        self.subject_type = str(self.class_name)


@dataclass(repr=False)
class InVivoSubject(StudySubject):
    """
    A living human or animal subject from whom measurements are taken. Used for clinical assays (lung function,
    BALF/sputum) and any assay performed on living subjects.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = ASSAY_BASE["InVivoSubject"]
    class_class_curie: ClassVar[str] = "assay_base:InVivoSubject"
    class_name: ClassVar[str] = "InVivoSubject"
    class_model_uri: ClassVar[URIRef] = SOMA.InVivoSubject

    id: Union[str, InVivoSubjectId] = None
    age: Optional[Union[dict, "QuantityValue"]] = None
    sex: Optional[str] = None
    subject_characteristics: Optional[str] = None
    disease_state: Optional[str] = None
    sample_type: Optional[Union[str, "SampleTypeEnum"]] = None
    collection_site: Optional[str] = None
    collection_date: Optional[Union[str, XSDDate]] = None
    sample_collection_method: Optional[str] = None
    clinical_context: Optional[str] = None
    member_of_cohort: Optional[Union[str, PopulationSubjectId]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, InVivoSubjectId):
            self.id = InVivoSubjectId(self.id)

        if self.age is not None and not isinstance(self.age, QuantityValue):
            self.age = QuantityValue(**as_dict(self.age))

        if self.sex is not None and not isinstance(self.sex, str):
            self.sex = str(self.sex)

        if self.subject_characteristics is not None and not isinstance(self.subject_characteristics, str):
            self.subject_characteristics = str(self.subject_characteristics)

        if self.disease_state is not None and not isinstance(self.disease_state, str):
            self.disease_state = str(self.disease_state)

        if self.sample_type is not None and not isinstance(self.sample_type, SampleTypeEnum):
            self.sample_type = SampleTypeEnum(self.sample_type)

        if self.collection_site is not None and not isinstance(self.collection_site, str):
            self.collection_site = str(self.collection_site)

        if self.collection_date is not None and not isinstance(self.collection_date, XSDDate):
            self.collection_date = XSDDate(self.collection_date)

        if self.sample_collection_method is not None and not isinstance(self.sample_collection_method, str):
            self.sample_collection_method = str(self.sample_collection_method)

        if self.clinical_context is not None and not isinstance(self.clinical_context, str):
            self.clinical_context = str(self.clinical_context)

        if self.member_of_cohort is not None and not isinstance(self.member_of_cohort, PopulationSubjectId):
            self.member_of_cohort = PopulationSubjectId(self.member_of_cohort)

        super().__post_init__(**kwargs)
        self.subject_type = str(self.class_name)


@dataclass(repr=False)
class PopulationSubject(StudySubject):
    """
    A population or cohort of subjects studied in aggregate. Used for epidemiological or population-level analyses.
    Can optionally hold references to individual InVivoSubject members.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = ASSAY_BASE["PopulationSubject"]
    class_class_curie: ClassVar[str] = "assay_base:PopulationSubject"
    class_name: ClassVar[str] = "PopulationSubject"
    class_model_uri: ClassVar[URIRef] = SOMA.PopulationSubject

    id: Union[str, PopulationSubjectId] = None
    cohort_size: Optional[int] = None
    inclusion_criteria: Optional[str] = None
    age_range: Optional[Union[dict, "QuantityRange"]] = None
    subjects: Optional[Union[dict[Union[str, InVivoSubjectId], Union[dict, InVivoSubject]], list[Union[dict, InVivoSubject]]]] = empty_dict()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, PopulationSubjectId):
            self.id = PopulationSubjectId(self.id)

        if self.cohort_size is not None and not isinstance(self.cohort_size, int):
            self.cohort_size = int(self.cohort_size)

        if self.inclusion_criteria is not None and not isinstance(self.inclusion_criteria, str):
            self.inclusion_criteria = str(self.inclusion_criteria)

        if self.age_range is not None and not isinstance(self.age_range, QuantityRange):
            self.age_range = QuantityRange(**as_dict(self.age_range))

        self._normalize_inlined_as_list(slot_name="subjects", slot_type=InVivoSubject, key_name="id", keyed=True)

        super().__post_init__(**kwargs)
        self.subject_type = str(self.class_name)


@dataclass(repr=False)
class Protocol(NamedThing):
    """
    A detailed set of steps for how to perform a specific assay. Protocols ensure reproducibility across laboratories.
    Contains universal slots; domain-specific details are in protocol subclasses (ImagingProtocol, StainingProtocol,
    etc.). Protocols can reference other protocols via sub_protocols to represent composite workflows (e.g., sample
    preparation, wash steps, or post-processing protocols that are shared across assays).
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = OBI["0000272"]
    class_class_curie: ClassVar[str] = "OBI:0000272"
    class_name: ClassVar[str] = "Protocol"
    class_model_uri: ClassVar[URIRef] = SOMA.Protocol

    id: Union[str, ProtocolId] = None
    protocol_type: Optional[str] = None
    protocol_version: Optional[str] = None
    equipment_required: Optional[Union[str, list[str]]] = empty_list()
    sub_protocols: Optional[Union[dict[Union[str, ProtocolId], Union[dict, "Protocol"]], list[Union[dict, "Protocol"]]]] = empty_dict()
    quality_control_criteria: Optional[str] = None
    replicate_requirements: Optional[int] = None
    protocol_author: Optional[str] = None
    institution: Optional[str] = None
    publication_reference: Optional[str] = None
    last_updated: Optional[Union[str, XSDDate]] = None
    validation_status: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, ProtocolId):
            self.id = ProtocolId(self.id)

        self.protocol_type = str(self.class_name)

        if self.protocol_version is not None and not isinstance(self.protocol_version, str):
            self.protocol_version = str(self.protocol_version)

        if not isinstance(self.equipment_required, list):
            self.equipment_required = [self.equipment_required] if self.equipment_required is not None else []
        self.equipment_required = [v if isinstance(v, str) else str(v) for v in self.equipment_required]

        self._normalize_inlined_as_list(slot_name="sub_protocols", slot_type=Protocol, key_name="id", keyed=True)

        if self.quality_control_criteria is not None and not isinstance(self.quality_control_criteria, str):
            self.quality_control_criteria = str(self.quality_control_criteria)

        if self.replicate_requirements is not None and not isinstance(self.replicate_requirements, int):
            self.replicate_requirements = int(self.replicate_requirements)

        if self.protocol_author is not None and not isinstance(self.protocol_author, str):
            self.protocol_author = str(self.protocol_author)

        if self.institution is not None and not isinstance(self.institution, str):
            self.institution = str(self.institution)

        if self.publication_reference is not None and not isinstance(self.publication_reference, str):
            self.publication_reference = str(self.publication_reference)

        if self.last_updated is not None and not isinstance(self.last_updated, XSDDate):
            self.last_updated = XSDDate(self.last_updated)

        if self.validation_status is not None and not isinstance(self.validation_status, str):
            self.validation_status = str(self.validation_status)

        super().__post_init__(**kwargs)


    def __new__(cls, *args, **kwargs):

        type_designator = "protocol_type"
        if not type_designator in kwargs:
            return super().__new__(cls,*args,**kwargs)
        else:
            type_designator_value = kwargs[type_designator]
            target_cls = cls._class_for("class_name", type_designator_value)


            if target_cls is None:
                raise ValueError(f"Wrong type designator value: class {cls.__name__} "
                                 f"has no subclass with ['class_name']='{kwargs[type_designator]}'")
            return super().__new__(target_cls,*args,**kwargs)



@dataclass(repr=False)
class ImagingProtocol(Protocol):
    """
    Protocol for imaging-based assays (CBF, ASL, MCC). Captures frame rate, duration, resolution, and tracer/labeling
    details.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = ASSAY_BASE["ImagingProtocol"]
    class_class_curie: ClassVar[str] = "assay_base:ImagingProtocol"
    class_name: ClassVar[str] = "ImagingProtocol"
    class_model_uri: ClassVar[URIRef] = SOMA.ImagingProtocol

    id: Union[str, ImagingProtocolId] = None
    imaging_frame_rate: Optional[Union[dict, "QuantityValue"]] = None
    imaging_duration: Optional[Union[dict, "QuantityValue"]] = None
    spatial_resolution: Optional[Union[dict, "QuantityValue"]] = None
    fluorescent_labeling: Optional[str] = None
    fluorescent_tracer: Optional[str] = None
    evaporation_prevention: Optional[str] = None
    particle_tracking_method: Optional[str] = None
    temperature_control: Optional[Union[dict, "QuantityValue"]] = None
    humidity_control: Optional[Union[dict, "QuantityValue"]] = None
    particle_size: Optional[Union[dict, "QuantityValue"]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, ImagingProtocolId):
            self.id = ImagingProtocolId(self.id)

        if self.imaging_frame_rate is not None and not isinstance(self.imaging_frame_rate, QuantityValue):
            self.imaging_frame_rate = QuantityValue(**as_dict(self.imaging_frame_rate))

        if self.imaging_duration is not None and not isinstance(self.imaging_duration, QuantityValue):
            self.imaging_duration = QuantityValue(**as_dict(self.imaging_duration))

        if self.spatial_resolution is not None and not isinstance(self.spatial_resolution, QuantityValue):
            self.spatial_resolution = QuantityValue(**as_dict(self.spatial_resolution))

        if self.fluorescent_labeling is not None and not isinstance(self.fluorescent_labeling, str):
            self.fluorescent_labeling = str(self.fluorescent_labeling)

        if self.fluorescent_tracer is not None and not isinstance(self.fluorescent_tracer, str):
            self.fluorescent_tracer = str(self.fluorescent_tracer)

        if self.evaporation_prevention is not None and not isinstance(self.evaporation_prevention, str):
            self.evaporation_prevention = str(self.evaporation_prevention)

        if self.particle_tracking_method is not None and not isinstance(self.particle_tracking_method, str):
            self.particle_tracking_method = str(self.particle_tracking_method)

        if self.temperature_control is not None and not isinstance(self.temperature_control, QuantityValue):
            self.temperature_control = QuantityValue(**as_dict(self.temperature_control))

        if self.humidity_control is not None and not isinstance(self.humidity_control, QuantityValue):
            self.humidity_control = QuantityValue(**as_dict(self.humidity_control))

        if self.particle_size is not None and not isinstance(self.particle_size, QuantityValue):
            self.particle_size = QuantityValue(**as_dict(self.particle_size))

        super().__post_init__(**kwargs)
        self.protocol_type = str(self.class_name)


@dataclass(repr=False)
class StainingProtocol(Protocol):
    """
    Protocol for staining-based assays (goblet cell, immunofluorescence). Captures staining type, antibodies,
    fixation, and detection details.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = ASSAY_BASE["StainingProtocol"]
    class_class_curie: ClassVar[str] = "assay_base:StainingProtocol"
    class_name: ClassVar[str] = "StainingProtocol"
    class_model_uri: ClassVar[URIRef] = SOMA.StainingProtocol

    id: Union[str, StainingProtocolId] = None
    staining_type: Optional[str] = None
    antibodies_used: Optional[Union[str, list[str]]] = empty_list()
    detection_method: Optional[str] = None
    normalization_method: Optional[str] = None
    fixation_method: Optional[str] = None
    counterstain: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, StainingProtocolId):
            self.id = StainingProtocolId(self.id)

        if self.staining_type is not None and not isinstance(self.staining_type, str):
            self.staining_type = str(self.staining_type)

        if not isinstance(self.antibodies_used, list):
            self.antibodies_used = [self.antibodies_used] if self.antibodies_used is not None else []
        self.antibodies_used = [v if isinstance(v, str) else str(v) for v in self.antibodies_used]

        if self.detection_method is not None and not isinstance(self.detection_method, str):
            self.detection_method = str(self.detection_method)

        if self.normalization_method is not None and not isinstance(self.normalization_method, str):
            self.normalization_method = str(self.normalization_method)

        if self.fixation_method is not None and not isinstance(self.fixation_method, str):
            self.fixation_method = str(self.fixation_method)

        if self.counterstain is not None and not isinstance(self.counterstain, str):
            self.counterstain = str(self.counterstain)

        super().__post_init__(**kwargs)
        self.protocol_type = str(self.class_name)


@dataclass(repr=False)
class SpirometryProtocol(Protocol):
    """
    Protocol for lung function / spirometry assays. Captures spirometry standards, bronchodilator details, and
    plethysmography method.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = ASSAY_BASE["SpirometryProtocol"]
    class_class_curie: ClassVar[str] = "assay_base:SpirometryProtocol"
    class_name: ClassVar[str] = "SpirometryProtocol"
    class_model_uri: ClassVar[URIRef] = SOMA.SpirometryProtocol

    id: Union[str, SpirometryProtocolId] = None
    spirometry_standard: Optional[str] = None
    bronchodilator_agent: Optional[str] = None
    bronchodilator_dose: Optional[Union[dict, "QuantityValue"]] = None
    plethysmography_method: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, SpirometryProtocolId):
            self.id = SpirometryProtocolId(self.id)

        if self.spirometry_standard is not None and not isinstance(self.spirometry_standard, str):
            self.spirometry_standard = str(self.spirometry_standard)

        if self.bronchodilator_agent is not None and not isinstance(self.bronchodilator_agent, str):
            self.bronchodilator_agent = str(self.bronchodilator_agent)

        if self.bronchodilator_dose is not None and not isinstance(self.bronchodilator_dose, QuantityValue):
            self.bronchodilator_dose = QuantityValue(**as_dict(self.bronchodilator_dose))

        if self.plethysmography_method is not None and not isinstance(self.plethysmography_method, str):
            self.plethysmography_method = str(self.plethysmography_method)

        super().__post_init__(**kwargs)
        self.protocol_type = str(self.class_name)


@dataclass(repr=False)
class MolecularAssayProtocol(Protocol):
    """
    Protocol for molecular biology assays (qRT-PCR, Western blot, ELISA). Captures detection method, normalization,
    primers, and platform details.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = ASSAY_BASE["MolecularAssayProtocol"]
    class_class_curie: ClassVar[str] = "assay_base:MolecularAssayProtocol"
    class_name: ClassVar[str] = "MolecularAssayProtocol"
    class_model_uri: ClassVar[URIRef] = SOMA.MolecularAssayProtocol

    id: Union[str, MolecularAssayProtocolId] = None
    detection_method: Optional[str] = None
    normalization_method: Optional[str] = None
    antibodies_used: Optional[Union[str, list[str]]] = empty_list()
    primer_sequences: Optional[Union[str, list[str]]] = empty_list()
    reference_gene: Optional[str] = None
    lysis_buffer: Optional[str] = None
    platform: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, MolecularAssayProtocolId):
            self.id = MolecularAssayProtocolId(self.id)

        if self.detection_method is not None and not isinstance(self.detection_method, str):
            self.detection_method = str(self.detection_method)

        if self.normalization_method is not None and not isinstance(self.normalization_method, str):
            self.normalization_method = str(self.normalization_method)

        if not isinstance(self.antibodies_used, list):
            self.antibodies_used = [self.antibodies_used] if self.antibodies_used is not None else []
        self.antibodies_used = [v if isinstance(v, str) else str(v) for v in self.antibodies_used]

        if not isinstance(self.primer_sequences, list):
            self.primer_sequences = [self.primer_sequences] if self.primer_sequences is not None else []
        self.primer_sequences = [v if isinstance(v, str) else str(v) for v in self.primer_sequences]

        if self.reference_gene is not None and not isinstance(self.reference_gene, str):
            self.reference_gene = str(self.reference_gene)

        if self.lysis_buffer is not None and not isinstance(self.lysis_buffer, str):
            self.lysis_buffer = str(self.lysis_buffer)

        if self.platform is not None and not isinstance(self.platform, str):
            self.platform = str(self.platform)

        super().__post_init__(**kwargs)
        self.protocol_type = str(self.class_name)


@dataclass(repr=False)
class QuantityValue(YAMLRoot):
    """
    A quantity with a numeric value and unit of measurement. Used for all measurement values in assays. Optionally
    records what kind of central value this is (mean, median, single measurement), the reported variability around it
    (SD, SEM, confidence interval, range), and the number of subjects or replicates behind it. Keeping variability
    separate from the central value lets downstream analyses use each independently.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = ASSAY_BASE["QuantityValue"]
    class_class_curie: ClassVar[str] = "assay_base:QuantityValue"
    class_name: ClassVar[str] = "QuantityValue"
    class_model_uri: ClassVar[URIRef] = SOMA.QuantityValue

    value: Optional[str] = None
    unit: Optional[Union[dict, "Unit"]] = None
    central_tendency: Optional[Union[str, "CentralTendencyEnum"]] = None
    variability: Optional[Union[dict, "Variability"]] = None
    sample_size: Optional[int] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.value is not None and not isinstance(self.value, str):
            self.value = str(self.value)

        if self.unit is not None and not isinstance(self.unit, Unit):
            self.unit = Unit(**as_dict(self.unit))

        if self.central_tendency is not None and not isinstance(self.central_tendency, CentralTendencyEnum):
            self.central_tendency = CentralTendencyEnum(self.central_tendency)

        if self.variability is not None and not isinstance(self.variability, Variability):
            self.variability = Variability(**as_dict(self.variability))

        if self.sample_size is not None and not isinstance(self.sample_size, int):
            self.sample_size = int(self.sample_size)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Variability(YAMLRoot):
    """
    The reported spread or uncertainty around a measured value, kept separate from the value itself because papers
    report it in different forms. Use variability_type to say what was reported (standard deviation, standard error,
    confidence interval, range) and either a single magnitude (value) or bounds (lower_bound/upper_bound), with a unit
    when it differs from the measurement's unit.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = ASSAY_BASE["Variability"]
    class_class_curie: ClassVar[str] = "assay_base:Variability"
    class_name: ClassVar[str] = "Variability"
    class_model_uri: ClassVar[URIRef] = SOMA.Variability

    variability_type: Optional[Union[str, "VariabilityTypeEnum"]] = None
    value: Optional[str] = None
    lower_bound: Optional[str] = None
    upper_bound: Optional[str] = None
    unit: Optional[Union[dict, "Unit"]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.variability_type is not None and not isinstance(self.variability_type, VariabilityTypeEnum):
            self.variability_type = VariabilityTypeEnum(self.variability_type)

        if self.value is not None and not isinstance(self.value, str):
            self.value = str(self.value)

        if self.lower_bound is not None and not isinstance(self.lower_bound, str):
            self.lower_bound = str(self.lower_bound)

        if self.upper_bound is not None and not isinstance(self.upper_bound, str):
            self.upper_bound = str(self.upper_bound)

        if self.unit is not None and not isinstance(self.unit, Unit):
            self.unit = Unit(**as_dict(self.unit))

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Unit(YAMLRoot):
    """
    A unit of measurement from a standard ontology (UO, UCUM, QUDT, STATO).
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = ASSAY_BASE["Unit"]
    class_class_curie: ClassVar[str] = "assay_base:Unit"
    class_name: ClassVar[str] = "Unit"
    class_model_uri: ClassVar[URIRef] = SOMA.Unit

    id: Union[str, UnitId] = None
    name: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, UnitId):
            self.id = UnitId(self.id)

        if self.name is not None and not isinstance(self.name, str):
            self.name = str(self.name)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class CellTypeReference(NamedThing):
    """
    A reference to a cell type from the Cell Ontology (CL).
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = ASSAY_BASE["CellTypeReference"]
    class_class_curie: ClassVar[str] = "assay_base:CellTypeReference"
    class_name: ClassVar[str] = "CellTypeReference"
    class_model_uri: ClassVar[URIRef] = SOMA.CellTypeReference

    id: Union[str, CellTypeReferenceId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, CellTypeReferenceId):
            self.id = CellTypeReferenceId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class SpeciesReference(NamedThing):
    """
    A reference to a species from the NCBI Taxonomy. This is a term holder, not a kind of study subject: it is the
    value of the species slot on a StudySubject or CellLine (e.g., a human cohort carries species = NCBITaxon:9606
    Homo sapiens), the same way CellTypeReference holds a Cell Ontology term for cell_type.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = ASSAY_BASE["SpeciesReference"]
    class_class_curie: ClassVar[str] = "assay_base:SpeciesReference"
    class_name: ClassVar[str] = "SpeciesReference"
    class_model_uri: ClassVar[URIRef] = SOMA.SpeciesReference

    id: Union[str, SpeciesReferenceId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, SpeciesReferenceId):
            self.id = SpeciesReferenceId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class ChemicalEntityReference(NamedThing):
    """
    A reference to a chemical entity from CHEBI, an exposure concept from ECTO, or an environmental material from ENVO
    (e.g. particulate matter, which is an ENVO concept, not a CHEBI chemical).
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = ASSAY_BASE["ChemicalEntityReference"]
    class_class_curie: ClassVar[str] = "assay_base:ChemicalEntityReference"
    class_name: ClassVar[str] = "ChemicalEntityReference"
    class_model_uri: ClassVar[URIRef] = SOMA.ChemicalEntityReference

    id: Union[str, ChemicalEntityReferenceId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, ChemicalEntityReferenceId):
            self.id = ChemicalEntityReferenceId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class AnatomicalEntityReference(NamedThing):
    """
    A reference to an anatomical entity from UBERON.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = ASSAY_BASE["AnatomicalEntityReference"]
    class_class_curie: ClassVar[str] = "assay_base:AnatomicalEntityReference"
    class_name: ClassVar[str] = "AnatomicalEntityReference"
    class_model_uri: ClassVar[URIRef] = SOMA.AnatomicalEntityReference

    id: Union[str, AnatomicalEntityReferenceId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, AnatomicalEntityReferenceId):
            self.id = AnatomicalEntityReferenceId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class ExposureCondition(NamedThing):
    """
    A structured description of an exposure or treatment applied to a biological system. Captures what agent was
    applied, at what concentration, for how long, and when the measurement was taken relative to exposure.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = ASSAY_BASE["ExposureCondition"]
    class_class_curie: ClassVar[str] = "assay_base:ExposureCondition"
    class_name: ClassVar[str] = "ExposureCondition"
    class_model_uri: ClassVar[URIRef] = SOMA.ExposureCondition

    id: Union[str, ExposureConditionId] = None
    exposure_agent: Optional[Union[dict, ChemicalEntityReference]] = None
    exposure_concentration: Optional[Union[dict, QuantityValue]] = None
    exposure_duration: Optional[Union[dict, QuantityValue]] = None
    timing_post_exposure: Optional[Union[dict, QuantityValue]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, ExposureConditionId):
            self.id = ExposureConditionId(self.id)

        if self.exposure_agent is not None and not isinstance(self.exposure_agent, ChemicalEntityReference):
            self.exposure_agent = ChemicalEntityReference(**as_dict(self.exposure_agent))

        if self.exposure_concentration is not None and not isinstance(self.exposure_concentration, QuantityValue):
            self.exposure_concentration = QuantityValue(**as_dict(self.exposure_concentration))

        if self.exposure_duration is not None and not isinstance(self.exposure_duration, QuantityValue):
            self.exposure_duration = QuantityValue(**as_dict(self.exposure_duration))

        if self.timing_post_exposure is not None and not isinstance(self.timing_post_exposure, QuantityValue):
            self.timing_post_exposure = QuantityValue(**as_dict(self.timing_post_exposure))

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class ResponseComparison(NamedThing):
    """
    An analysis-layer record describing the change in a measured response between a control/baseline group and a
    treated group. Lives alongside the extracted assay data rather than inside it: papers report changes in many forms
    (absolute difference, percent change, fold change, ratio), and downstream models need a single change value with
    an uncertainty measure. References the control and treated output records by id, names the measurement being
    compared, and states the kind, direction, and size of the change. Use derivation to record whether the change was
    reported in the paper or computed afterwards.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = ASSAY_BASE["ResponseComparison"]
    class_class_curie: ClassVar[str] = "assay_base:ResponseComparison"
    class_name: ClassVar[str] = "ResponseComparison"
    class_model_uri: ClassVar[URIRef] = SOMA.ResponseComparison

    id: Union[str, ResponseComparisonId] = None
    derived_from_assay: Optional[Union[str, AssayId]] = None
    compared_measurement: Optional[str] = None
    control_output: Optional[Union[str, AssayOutputMeasurementId]] = None
    treated_output: Optional[Union[str, AssayOutputMeasurementId]] = None
    change_type: Optional[Union[str, "ChangeTypeEnum"]] = None
    change_direction: Optional[Union[str, "ChangeDirectionEnum"]] = None
    change_value: Optional[Union[dict, QuantityValue]] = None
    p_value: Optional[float] = None
    statistical_test: Optional[str] = None
    derivation: Optional[Union[str, "DerivationEnum"]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, ResponseComparisonId):
            self.id = ResponseComparisonId(self.id)

        if self.derived_from_assay is not None and not isinstance(self.derived_from_assay, AssayId):
            self.derived_from_assay = AssayId(self.derived_from_assay)

        if self.compared_measurement is not None and not isinstance(self.compared_measurement, str):
            self.compared_measurement = str(self.compared_measurement)

        if self.control_output is not None and not isinstance(self.control_output, AssayOutputMeasurementId):
            self.control_output = AssayOutputMeasurementId(self.control_output)

        if self.treated_output is not None and not isinstance(self.treated_output, AssayOutputMeasurementId):
            self.treated_output = AssayOutputMeasurementId(self.treated_output)

        if self.change_type is not None and not isinstance(self.change_type, ChangeTypeEnum):
            self.change_type = ChangeTypeEnum(self.change_type)

        if self.change_direction is not None and not isinstance(self.change_direction, ChangeDirectionEnum):
            self.change_direction = ChangeDirectionEnum(self.change_direction)

        if self.change_value is not None and not isinstance(self.change_value, QuantityValue):
            self.change_value = QuantityValue(**as_dict(self.change_value))

        if self.p_value is not None and not isinstance(self.p_value, float):
            self.p_value = float(self.p_value)

        if self.statistical_test is not None and not isinstance(self.statistical_test, str):
            self.statistical_test = str(self.statistical_test)

        if self.derivation is not None and not isinstance(self.derivation, DerivationEnum):
            self.derivation = DerivationEnum(self.derivation)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class CellularSystem(ModelSystem):
    """
    Cell-based model systems that use living cells to model biological processes.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = ASSAY_BASE["CellularSystem"]
    class_class_curie: ClassVar[str] = "assay_base:CellularSystem"
    class_name: ClassVar[str] = "CellularSystem"
    class_model_uri: ClassVar[URIRef] = SOMA.CellularSystem

    id: Union[str, CellularSystemId] = None
    cell_line: Optional[Union[dict, "CellLine"]] = None
    primary_cell: Optional[Union[dict, CellTypeReference]] = None
    cell_type: Optional[Union[dict, CellTypeReference]] = None
    anatomical_origin: Optional[Union[dict, AnatomicalEntityReference]] = None
    cell_culture_growth_mode: Optional[Union[str, "CellCultureGrowthModeEnum"]] = None
    substrate_type: Optional[Union[str, "SubstrateTypeEnum"]] = None
    confluence_level: Optional[Union[dict, QuantityValue]] = None
    passage_number: Optional[int] = None
    seeding_density: Optional[Union[dict, QuantityValue]] = None
    coating: Optional[str] = None
    matrix_composition: Optional[str] = None
    size_range: Optional[Union[dict, "QuantityRange"]] = None
    organoid_type: Optional[str] = None
    cell_type_ratios: Optional[Union[str, list[str]]] = empty_list()
    culture_conditions: Optional[Union[dict, "CellCultureConditions"]] = None
    culture_media: Optional[Union[dict, "CellCultureMedium"]] = None
    days_at_differentiation: Optional[int] = None
    donor_info: Optional[str] = None
    replicates_per_donor: Optional[int] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, CellularSystemId):
            self.id = CellularSystemId(self.id)

        if self.cell_line is not None and not isinstance(self.cell_line, CellLine):
            self.cell_line = CellLine(**as_dict(self.cell_line))

        if self.primary_cell is not None and not isinstance(self.primary_cell, CellTypeReference):
            self.primary_cell = CellTypeReference(**as_dict(self.primary_cell))

        if self.cell_type is not None and not isinstance(self.cell_type, CellTypeReference):
            self.cell_type = CellTypeReference(**as_dict(self.cell_type))

        if self.anatomical_origin is not None and not isinstance(self.anatomical_origin, AnatomicalEntityReference):
            self.anatomical_origin = AnatomicalEntityReference(**as_dict(self.anatomical_origin))

        if self.cell_culture_growth_mode is not None and not isinstance(self.cell_culture_growth_mode, CellCultureGrowthModeEnum):
            self.cell_culture_growth_mode = CellCultureGrowthModeEnum(self.cell_culture_growth_mode)

        if self.substrate_type is not None and not isinstance(self.substrate_type, SubstrateTypeEnum):
            self.substrate_type = SubstrateTypeEnum(self.substrate_type)

        if self.confluence_level is not None and not isinstance(self.confluence_level, QuantityValue):
            self.confluence_level = QuantityValue(**as_dict(self.confluence_level))

        if self.passage_number is not None and not isinstance(self.passage_number, int):
            self.passage_number = int(self.passage_number)

        if self.seeding_density is not None and not isinstance(self.seeding_density, QuantityValue):
            self.seeding_density = QuantityValue(**as_dict(self.seeding_density))

        if self.coating is not None and not isinstance(self.coating, str):
            self.coating = str(self.coating)

        if self.matrix_composition is not None and not isinstance(self.matrix_composition, str):
            self.matrix_composition = str(self.matrix_composition)

        if self.size_range is not None and not isinstance(self.size_range, QuantityRange):
            self.size_range = QuantityRange(**as_dict(self.size_range))

        if self.organoid_type is not None and not isinstance(self.organoid_type, str):
            self.organoid_type = str(self.organoid_type)

        if not isinstance(self.cell_type_ratios, list):
            self.cell_type_ratios = [self.cell_type_ratios] if self.cell_type_ratios is not None else []
        self.cell_type_ratios = [v if isinstance(v, str) else str(v) for v in self.cell_type_ratios]

        if self.culture_conditions is not None and not isinstance(self.culture_conditions, CellCultureConditions):
            self.culture_conditions = CellCultureConditions(**as_dict(self.culture_conditions))

        if self.culture_media is not None and not isinstance(self.culture_media, CellCultureMedium):
            self.culture_media = CellCultureMedium(**as_dict(self.culture_media))

        if self.days_at_differentiation is not None and not isinstance(self.days_at_differentiation, int):
            self.days_at_differentiation = int(self.days_at_differentiation)

        if self.donor_info is not None and not isinstance(self.donor_info, str):
            self.donor_info = str(self.donor_info)

        if self.replicates_per_donor is not None and not isinstance(self.replicates_per_donor, int):
            self.replicates_per_donor = int(self.replicates_per_donor)

        super().__post_init__(**kwargs)
        self.subject_type = str(self.class_name)


@dataclass(repr=False)
class CellLine(NamedThing):
    """
    A cell line - a genetically stable cultured cell population.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = ASSAY_BASE["CellLine"]
    class_class_curie: ClassVar[str] = "assay_base:CellLine"
    class_name: ClassVar[str] = "CellLine"
    class_model_uri: ClassVar[URIRef] = SOMA.CellLine

    id: Union[str, CellLineId] = None
    cell_type: Optional[Union[dict, CellTypeReference]] = None
    species: Optional[Union[dict, SpeciesReference]] = None
    tissue_origin: Optional[str] = None
    disease_state: Optional[str] = None
    supplier: Optional[str] = None
    catalog_number: Optional[str] = None
    authentication_method: Optional[str] = None
    mycoplasma_status: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, CellLineId):
            self.id = CellLineId(self.id)

        if self.cell_type is not None and not isinstance(self.cell_type, CellTypeReference):
            self.cell_type = CellTypeReference(**as_dict(self.cell_type))

        if self.species is not None and not isinstance(self.species, SpeciesReference):
            self.species = SpeciesReference(**as_dict(self.species))

        if self.tissue_origin is not None and not isinstance(self.tissue_origin, str):
            self.tissue_origin = str(self.tissue_origin)

        if self.disease_state is not None and not isinstance(self.disease_state, str):
            self.disease_state = str(self.disease_state)

        if self.supplier is not None and not isinstance(self.supplier, str):
            self.supplier = str(self.supplier)

        if self.catalog_number is not None and not isinstance(self.catalog_number, str):
            self.catalog_number = str(self.catalog_number)

        if self.authentication_method is not None and not isinstance(self.authentication_method, str):
            self.authentication_method = str(self.authentication_method)

        if self.mycoplasma_status is not None and not isinstance(self.mycoplasma_status, str):
            self.mycoplasma_status = str(self.mycoplasma_status)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class CellCultureConditions(NamedThing):
    """
    Detailed cell culture parameters including medium, environment, and timing.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = ASSAY_BASE["CellCultureConditions"]
    class_class_curie: ClassVar[str] = "assay_base:CellCultureConditions"
    class_name: ClassVar[str] = "CellCultureConditions"
    class_model_uri: ClassVar[URIRef] = SOMA.CellCultureConditions

    id: Union[str, CellCultureConditionsId] = None
    culture_media: Optional[Union[dict, "CellCultureMedium"]] = None
    days_at_air_liquid_interface: Optional[int] = None
    passage_number: Optional[int] = None
    substrate_type: Optional[Union[str, "SubstrateTypeEnum"]] = None
    cell_culture_growth_mode: Optional[Union[str, "CellCultureGrowthModeEnum"]] = None
    donor_count: Optional[int] = None
    replicates_per_donor: Optional[int] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, CellCultureConditionsId):
            self.id = CellCultureConditionsId(self.id)

        if self.culture_media is not None and not isinstance(self.culture_media, CellCultureMedium):
            self.culture_media = CellCultureMedium(**as_dict(self.culture_media))

        if self.days_at_air_liquid_interface is not None and not isinstance(self.days_at_air_liquid_interface, int):
            self.days_at_air_liquid_interface = int(self.days_at_air_liquid_interface)

        if self.passage_number is not None and not isinstance(self.passage_number, int):
            self.passage_number = int(self.passage_number)

        if self.substrate_type is not None and not isinstance(self.substrate_type, SubstrateTypeEnum):
            self.substrate_type = SubstrateTypeEnum(self.substrate_type)

        if self.cell_culture_growth_mode is not None and not isinstance(self.cell_culture_growth_mode, CellCultureGrowthModeEnum):
            self.cell_culture_growth_mode = CellCultureGrowthModeEnum(self.cell_culture_growth_mode)

        if self.donor_count is not None and not isinstance(self.donor_count, int):
            self.donor_count = int(self.donor_count)

        if self.replicates_per_donor is not None and not isinstance(self.replicates_per_donor, int):
            self.replicates_per_donor = int(self.replicates_per_donor)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class CellCultureMedium(NamedThing):
    """
    Detailed formulation of cell culture medium including base medium and supplements.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = ASSAY_BASE["CellCultureMedium"]
    class_class_curie: ClassVar[str] = "assay_base:CellCultureMedium"
    class_name: ClassVar[str] = "CellCultureMedium"
    class_model_uri: ClassVar[URIRef] = SOMA.CellCultureMedium

    id: Union[str, CellCultureMediumId] = None
    base_medium: Optional[str] = None
    serum_type: Optional[str] = None
    serum_concentration: Optional[Union[dict, QuantityValue]] = None
    supplements: Optional[Union[dict[Union[str, MediumSupplementId], Union[dict, "MediumSupplement"]], list[Union[dict, "MediumSupplement"]]]] = empty_dict()
    osmolality: Optional[Union[dict, QuantityValue]] = None
    manufacturer: Optional[str] = None
    catalog_number: Optional[str] = None
    lot_number: Optional[str] = None
    preparation_date: Optional[Union[str, XSDDate]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, CellCultureMediumId):
            self.id = CellCultureMediumId(self.id)

        if self.base_medium is not None and not isinstance(self.base_medium, str):
            self.base_medium = str(self.base_medium)

        if self.serum_type is not None and not isinstance(self.serum_type, str):
            self.serum_type = str(self.serum_type)

        if self.serum_concentration is not None and not isinstance(self.serum_concentration, QuantityValue):
            self.serum_concentration = QuantityValue(**as_dict(self.serum_concentration))

        self._normalize_inlined_as_list(slot_name="supplements", slot_type=MediumSupplement, key_name="id", keyed=True)

        if self.osmolality is not None and not isinstance(self.osmolality, QuantityValue):
            self.osmolality = QuantityValue(**as_dict(self.osmolality))

        if self.manufacturer is not None and not isinstance(self.manufacturer, str):
            self.manufacturer = str(self.manufacturer)

        if self.catalog_number is not None and not isinstance(self.catalog_number, str):
            self.catalog_number = str(self.catalog_number)

        if self.lot_number is not None and not isinstance(self.lot_number, str):
            self.lot_number = str(self.lot_number)

        if self.preparation_date is not None and not isinstance(self.preparation_date, XSDDate):
            self.preparation_date = XSDDate(self.preparation_date)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class MediumSupplement(NamedThing):
    """
    Supplement or additive to cell culture medium.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = ASSAY_BASE["MediumSupplement"]
    class_class_curie: ClassVar[str] = "assay_base:MediumSupplement"
    class_name: ClassVar[str] = "MediumSupplement"
    class_model_uri: ClassVar[URIRef] = SOMA.MediumSupplement

    id: Union[str, MediumSupplementId] = None
    supplement_type: Optional[Union[str, "SupplementTypeEnum"]] = None
    concentration: Optional[Union[dict, QuantityValue]] = None
    manufacturer: Optional[str] = None
    catalog_number: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, MediumSupplementId):
            self.id = MediumSupplementId(self.id)

        if self.supplement_type is not None and not isinstance(self.supplement_type, SupplementTypeEnum):
            self.supplement_type = SupplementTypeEnum(self.supplement_type)

        if self.concentration is not None and not isinstance(self.concentration, QuantityValue):
            self.concentration = QuantityValue(**as_dict(self.concentration))

        if self.manufacturer is not None and not isinstance(self.manufacturer, str):
            self.manufacturer = str(self.manufacturer)

        if self.catalog_number is not None and not isinstance(self.catalog_number, str):
            self.catalog_number = str(self.catalog_number)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class QuantityRange(YAMLRoot):
    """
    A range of quantity values with minimum and maximum bounds.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = ASSAY_BASE["QuantityRange"]
    class_class_curie: ClassVar[str] = "assay_base:QuantityRange"
    class_name: ClassVar[str] = "QuantityRange"
    class_model_uri: ClassVar[URIRef] = SOMA.QuantityRange

    min_value: Optional[Union[dict, QuantityValue]] = None
    max_value: Optional[Union[dict, QuantityValue]] = None
    unit: Optional[Union[dict, Unit]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.min_value is not None and not isinstance(self.min_value, QuantityValue):
            self.min_value = QuantityValue(**as_dict(self.min_value))

        if self.max_value is not None and not isinstance(self.max_value, QuantityValue):
            self.max_value = QuantityValue(**as_dict(self.max_value))

        if self.unit is not None and not isinstance(self.unit, Unit):
            self.unit = Unit(**as_dict(self.unit))

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class CiliaryFunctionAssay(Assay):
    """
    Assay for measuring ciliary function including beat frequency, active area, cilia morphology, and ciliated cell
    populations. Informs on Key Event: "Decreased ciliary function" in respiratory AOPs.
    CONTEXT: Can be performed in vitro (tissue slices, spheroids) or in vivo (often using optical coherence
    tomography).
    TIER 1 slots (critical): beat_frequency_hz, active_area_percentage, cilia_length, cilia_per_cell,
    percentage_ciliated_cells, cell_type_ratios,
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = ASSAY_MICROSCHEMAS["CiliaryFunctionAssay"]
    class_class_curie: ClassVar[str] = "assay_microschemas:CiliaryFunctionAssay"
    class_name: ClassVar[str] = "CiliaryFunctionAssay"
    class_model_uri: ClassVar[URIRef] = SOMA.CiliaryFunctionAssay

    id: Union[str, CiliaryFunctionAssayId] = None
    analysis_software: Optional[str] = None
    airway_region: Optional[str] = None
    study_subject: Optional[Union[dict, StudySubject]] = None
    has_specified_output: Optional[Union[dict[Union[str, CiliaryFunctionOutputId], Union[dict, "CiliaryFunctionOutput"]], list[Union[dict, "CiliaryFunctionOutput"]]]] = empty_dict()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, CiliaryFunctionAssayId):
            self.id = CiliaryFunctionAssayId(self.id)

        if self.analysis_software is not None and not isinstance(self.analysis_software, str):
            self.analysis_software = str(self.analysis_software)

        if self.airway_region is not None and not isinstance(self.airway_region, str):
            self.airway_region = str(self.airway_region)

        if self.study_subject is not None and not isinstance(self.study_subject, StudySubject):
            self.study_subject = StudySubject(**as_dict(self.study_subject))

        self._normalize_inlined_as_list(slot_name="has_specified_output", slot_type=CiliaryFunctionOutput, key_name="id", keyed=True)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class CiliaryFunctionOutput(AssayOutputMeasurement):
    """
    Measurement results from a ciliary function assay. Contains the measured values for ciliary beat frequency, active
    area, cilia morphology, and ciliated cell populations.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = ASSAY_MICROSCHEMAS["CiliaryFunctionOutput"]
    class_class_curie: ClassVar[str] = "assay_microschemas:CiliaryFunctionOutput"
    class_name: ClassVar[str] = "CiliaryFunctionOutput"
    class_model_uri: ClassVar[URIRef] = SOMA.CiliaryFunctionOutput

    id: Union[str, CiliaryFunctionOutputId] = None
    beat_frequency_hz: Optional[Union[dict, QuantityValue]] = None
    active_area_percentage: Optional[Union[dict, QuantityValue]] = None
    cilia_length: Optional[Union[dict, QuantityValue]] = None
    cilia_per_cell: Optional[Union[dict, QuantityValue]] = None
    percentage_ciliated_cells: Optional[Union[dict, QuantityValue]] = None
    cell_type_ratios: Optional[Union[str, list[str]]] = empty_list()
    ciliary_motion_patterns: Optional[Union[str, "CiliaryMotionPatternEnum"]] = None
    ciliary_beat_amplitude: Optional[Union[dict, QuantityValue]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, CiliaryFunctionOutputId):
            self.id = CiliaryFunctionOutputId(self.id)

        if self.beat_frequency_hz is not None and not isinstance(self.beat_frequency_hz, QuantityValue):
            self.beat_frequency_hz = QuantityValue(**as_dict(self.beat_frequency_hz))

        if self.active_area_percentage is not None and not isinstance(self.active_area_percentage, QuantityValue):
            self.active_area_percentage = QuantityValue(**as_dict(self.active_area_percentage))

        if self.cilia_length is not None and not isinstance(self.cilia_length, QuantityValue):
            self.cilia_length = QuantityValue(**as_dict(self.cilia_length))

        if self.cilia_per_cell is not None and not isinstance(self.cilia_per_cell, QuantityValue):
            self.cilia_per_cell = QuantityValue(**as_dict(self.cilia_per_cell))

        if self.percentage_ciliated_cells is not None and not isinstance(self.percentage_ciliated_cells, QuantityValue):
            self.percentage_ciliated_cells = QuantityValue(**as_dict(self.percentage_ciliated_cells))

        if not isinstance(self.cell_type_ratios, list):
            self.cell_type_ratios = [self.cell_type_ratios] if self.cell_type_ratios is not None else []
        self.cell_type_ratios = [v if isinstance(v, str) else str(v) for v in self.cell_type_ratios]

        if self.ciliary_motion_patterns is not None and not isinstance(self.ciliary_motion_patterns, CiliaryMotionPatternEnum):
            self.ciliary_motion_patterns = CiliaryMotionPatternEnum(self.ciliary_motion_patterns)

        if self.ciliary_beat_amplitude is not None and not isinstance(self.ciliary_beat_amplitude, QuantityValue):
            self.ciliary_beat_amplitude = QuantityValue(**as_dict(self.ciliary_beat_amplitude))

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class ASLAssay(Assay):
    """
    Assay for measuring airway surface liquid properties including ASL height, periciliary layer depth, and ion
    composition. Informs on Key Event: "Decreased ASL height" or "Altered airway hydration" in CF-related AOPs.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = ASSAY_MICROSCHEMAS["ASLAssay"]
    class_class_curie: ClassVar[str] = "assay_microschemas:ASLAssay"
    class_name: ClassVar[str] = "ASLAssay"
    class_model_uri: ClassVar[URIRef] = SOMA.ASLAssay

    id: Union[str, ASLAssayId] = None
    has_specified_output: Optional[Union[dict[Union[str, ASLOutputId], Union[dict, "ASLOutput"]], list[Union[dict, "ASLOutput"]]]] = empty_dict()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, ASLAssayId):
            self.id = ASLAssayId(self.id)

        self._normalize_inlined_as_list(slot_name="has_specified_output", slot_type=ASLOutput, key_name="id", keyed=True)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class ASLOutput(AssayOutputMeasurement):
    """
    Measurement results from an airway surface liquid assay. Contains the measured values for ASL height, periciliary
    layer depth, and ion composition.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = ASSAY_MICROSCHEMAS["ASLOutput"]
    class_class_curie: ClassVar[str] = "assay_microschemas:ASLOutput"
    class_name: ClassVar[str] = "ASLOutput"
    class_model_uri: ClassVar[URIRef] = SOMA.ASLOutput

    id: Union[str, ASLOutputId] = None
    asl_height_um: Optional[Union[dict, QuantityValue]] = None
    periciliary_layer_depth: Optional[Union[dict, QuantityValue]] = None
    mucus_layer_thickness: Optional[Union[dict, QuantityValue]] = None
    ion_composition: Optional[str] = None
    asl_ph: Optional[Union[dict, QuantityValue]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, ASLOutputId):
            self.id = ASLOutputId(self.id)

        if self.asl_height_um is not None and not isinstance(self.asl_height_um, QuantityValue):
            self.asl_height_um = QuantityValue(**as_dict(self.asl_height_um))

        if self.periciliary_layer_depth is not None and not isinstance(self.periciliary_layer_depth, QuantityValue):
            self.periciliary_layer_depth = QuantityValue(**as_dict(self.periciliary_layer_depth))

        if self.mucus_layer_thickness is not None and not isinstance(self.mucus_layer_thickness, QuantityValue):
            self.mucus_layer_thickness = QuantityValue(**as_dict(self.mucus_layer_thickness))

        if self.ion_composition is not None and not isinstance(self.ion_composition, str):
            self.ion_composition = str(self.ion_composition)

        if self.asl_ph is not None and not isinstance(self.asl_ph, QuantityValue):
            self.asl_ph = QuantityValue(**as_dict(self.asl_ph))

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class MucociliaryClearanceAssay(Assay):
    """
    Assay for measuring mucociliary clearance and transport. Informs on Key Event: "Impaired mucociliary clearance" in
    respiratory AOPs. TIER 1 slots (critical): transport_rate, directionality.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = ASSAY_MICROSCHEMAS["MucociliaryClearanceAssay"]
    class_class_curie: ClassVar[str] = "assay_microschemas:MucociliaryClearanceAssay"
    class_name: ClassVar[str] = "MucociliaryClearanceAssay"
    class_model_uri: ClassVar[URIRef] = SOMA.MucociliaryClearanceAssay

    id: Union[str, MucociliaryClearanceAssayId] = None
    mucus_composition: Optional[str] = None
    has_specified_output: Optional[Union[dict[Union[str, MucociliaryClearanceOutputId], Union[dict, "MucociliaryClearanceOutput"]], list[Union[dict, "MucociliaryClearanceOutput"]]]] = empty_dict()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, MucociliaryClearanceAssayId):
            self.id = MucociliaryClearanceAssayId(self.id)

        if self.mucus_composition is not None and not isinstance(self.mucus_composition, str):
            self.mucus_composition = str(self.mucus_composition)

        self._normalize_inlined_as_list(slot_name="has_specified_output", slot_type=MucociliaryClearanceOutput, key_name="id", keyed=True)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class MucociliaryClearanceOutput(AssayOutputMeasurement):
    """
    Measurement results from a mucociliary clearance assay. Contains the measured values for transport rate,
    directionality, and clearance metrics.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = ASSAY_MICROSCHEMAS["MucociliaryClearanceOutput"]
    class_class_curie: ClassVar[str] = "assay_microschemas:MucociliaryClearanceOutput"
    class_name: ClassVar[str] = "MucociliaryClearanceOutput"
    class_model_uri: ClassVar[URIRef] = SOMA.MucociliaryClearanceOutput

    id: Union[str, MucociliaryClearanceOutputId] = None
    transport_rate: Optional[Union[dict, QuantityValue]] = None
    transport_directionality: Optional[Union[str, "DirectionalityEnum"]] = None
    mucus_layer_thickness: Optional[Union[dict, QuantityValue]] = None
    percentage_active_transport: Optional[Union[dict, QuantityValue]] = None
    particle_clearance_time: Optional[Union[dict, QuantityValue]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, MucociliaryClearanceOutputId):
            self.id = MucociliaryClearanceOutputId(self.id)

        if self.transport_rate is not None and not isinstance(self.transport_rate, QuantityValue):
            self.transport_rate = QuantityValue(**as_dict(self.transport_rate))

        if self.transport_directionality is not None and not isinstance(self.transport_directionality, DirectionalityEnum):
            self.transport_directionality = DirectionalityEnum(self.transport_directionality)

        if self.mucus_layer_thickness is not None and not isinstance(self.mucus_layer_thickness, QuantityValue):
            self.mucus_layer_thickness = QuantityValue(**as_dict(self.mucus_layer_thickness))

        if self.percentage_active_transport is not None and not isinstance(self.percentage_active_transport, QuantityValue):
            self.percentage_active_transport = QuantityValue(**as_dict(self.percentage_active_transport))

        if self.particle_clearance_time is not None and not isinstance(self.particle_clearance_time, QuantityValue):
            self.particle_clearance_time = QuantityValue(**as_dict(self.particle_clearance_time))

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class OxidativeStressAssay(Assay):
    """
    Assay for measuring oxidative stress markers. Informs on Key Event: "Increased oxidative stress" - often a
    Molecular Initiating Event (MIE) in respiratory toxicology AOPs. TIER 1 slots (critical): All surrogate markers
    for oxidative stress. Multiple detection methods expected - no single "best" for lung function.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = ASSAY_MICROSCHEMAS["OxidativeStressAssay"]
    class_class_curie: ClassVar[str] = "assay_microschemas:OxidativeStressAssay"
    class_name: ClassVar[str] = "OxidativeStressAssay"
    class_model_uri: ClassVar[URIRef] = SOMA.OxidativeStressAssay

    id: Union[str, OxidativeStressAssayId] = None
    ros_probe_type: Optional[str] = None
    has_specified_output: Optional[Union[dict[Union[str, OxidativeStressOutputId], Union[dict, "OxidativeStressOutput"]], list[Union[dict, "OxidativeStressOutput"]]]] = empty_dict()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, OxidativeStressAssayId):
            self.id = OxidativeStressAssayId(self.id)

        if self.ros_probe_type is not None and not isinstance(self.ros_probe_type, str):
            self.ros_probe_type = str(self.ros_probe_type)

        self._normalize_inlined_as_list(slot_name="has_specified_output", slot_type=OxidativeStressOutput, key_name="id", keyed=True)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class OxidativeStressOutput(AssayOutputMeasurement):
    """
    Measurement results from an oxidative stress assay. Contains all surrogate markers for oxidative stress including
    ROS levels, lipid peroxidation, protein oxidation, DNA damage, and antioxidant capacity.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = ASSAY_MICROSCHEMAS["OxidativeStressOutput"]
    class_class_curie: ClassVar[str] = "assay_microschemas:OxidativeStressOutput"
    class_name: ClassVar[str] = "OxidativeStressOutput"
    class_model_uri: ClassVar[URIRef] = SOMA.OxidativeStressOutput

    id: Union[str, OxidativeStressOutputId] = None
    reactive_oxygen_species: Optional[Union[dict, QuantityValue]] = None
    lipid_peroxidation: Optional[Union[dict, QuantityValue]] = None
    malondialdehyde_level: Optional[Union[dict, QuantityValue]] = None
    four_hydroxynonenal_level: Optional[Union[dict, QuantityValue]] = None
    eight_isoprostane_level: Optional[Union[dict, QuantityValue]] = None
    protein_oxidation_markers: Optional[Union[str, list[str]]] = empty_list()
    protein_carbonyl_content: Optional[Union[dict, QuantityValue]] = None
    nitrotyrosine_level: Optional[Union[dict, QuantityValue]] = None
    dna_damage_markers: Optional[Union[dict, QuantityValue]] = None
    eight_ohdg_level: Optional[Union[dict, QuantityValue]] = None
    antioxidant_capacity: Optional[Union[dict, QuantityValue]] = None
    glutathione_ratio: Optional[Union[dict, QuantityValue]] = None
    antioxidant_enzyme_activities: Optional[str] = None
    superoxide_dismutase_activity: Optional[Union[dict, QuantityValue]] = None
    catalase_activity: Optional[Union[dict, QuantityValue]] = None
    glutathione_peroxidase_activity: Optional[Union[dict, QuantityValue]] = None
    total_antioxidant_capacity: Optional[Union[dict, QuantityValue]] = None
    nrf2_activation: Optional[Union[dict, QuantityValue]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, OxidativeStressOutputId):
            self.id = OxidativeStressOutputId(self.id)

        if self.reactive_oxygen_species is not None and not isinstance(self.reactive_oxygen_species, QuantityValue):
            self.reactive_oxygen_species = QuantityValue(**as_dict(self.reactive_oxygen_species))

        if self.lipid_peroxidation is not None and not isinstance(self.lipid_peroxidation, QuantityValue):
            self.lipid_peroxidation = QuantityValue(**as_dict(self.lipid_peroxidation))

        if self.malondialdehyde_level is not None and not isinstance(self.malondialdehyde_level, QuantityValue):
            self.malondialdehyde_level = QuantityValue(**as_dict(self.malondialdehyde_level))

        if self.four_hydroxynonenal_level is not None and not isinstance(self.four_hydroxynonenal_level, QuantityValue):
            self.four_hydroxynonenal_level = QuantityValue(**as_dict(self.four_hydroxynonenal_level))

        if self.eight_isoprostane_level is not None and not isinstance(self.eight_isoprostane_level, QuantityValue):
            self.eight_isoprostane_level = QuantityValue(**as_dict(self.eight_isoprostane_level))

        if not isinstance(self.protein_oxidation_markers, list):
            self.protein_oxidation_markers = [self.protein_oxidation_markers] if self.protein_oxidation_markers is not None else []
        self.protein_oxidation_markers = [v if isinstance(v, str) else str(v) for v in self.protein_oxidation_markers]

        if self.protein_carbonyl_content is not None and not isinstance(self.protein_carbonyl_content, QuantityValue):
            self.protein_carbonyl_content = QuantityValue(**as_dict(self.protein_carbonyl_content))

        if self.nitrotyrosine_level is not None and not isinstance(self.nitrotyrosine_level, QuantityValue):
            self.nitrotyrosine_level = QuantityValue(**as_dict(self.nitrotyrosine_level))

        if self.dna_damage_markers is not None and not isinstance(self.dna_damage_markers, QuantityValue):
            self.dna_damage_markers = QuantityValue(**as_dict(self.dna_damage_markers))

        if self.eight_ohdg_level is not None and not isinstance(self.eight_ohdg_level, QuantityValue):
            self.eight_ohdg_level = QuantityValue(**as_dict(self.eight_ohdg_level))

        if self.antioxidant_capacity is not None and not isinstance(self.antioxidant_capacity, QuantityValue):
            self.antioxidant_capacity = QuantityValue(**as_dict(self.antioxidant_capacity))

        if self.glutathione_ratio is not None and not isinstance(self.glutathione_ratio, QuantityValue):
            self.glutathione_ratio = QuantityValue(**as_dict(self.glutathione_ratio))

        if self.antioxidant_enzyme_activities is not None and not isinstance(self.antioxidant_enzyme_activities, str):
            self.antioxidant_enzyme_activities = str(self.antioxidant_enzyme_activities)

        if self.superoxide_dismutase_activity is not None and not isinstance(self.superoxide_dismutase_activity, QuantityValue):
            self.superoxide_dismutase_activity = QuantityValue(**as_dict(self.superoxide_dismutase_activity))

        if self.catalase_activity is not None and not isinstance(self.catalase_activity, QuantityValue):
            self.catalase_activity = QuantityValue(**as_dict(self.catalase_activity))

        if self.glutathione_peroxidase_activity is not None and not isinstance(self.glutathione_peroxidase_activity, QuantityValue):
            self.glutathione_peroxidase_activity = QuantityValue(**as_dict(self.glutathione_peroxidase_activity))

        if self.total_antioxidant_capacity is not None and not isinstance(self.total_antioxidant_capacity, QuantityValue):
            self.total_antioxidant_capacity = QuantityValue(**as_dict(self.total_antioxidant_capacity))

        if self.nrf2_activation is not None and not isinstance(self.nrf2_activation, QuantityValue):
            self.nrf2_activation = QuantityValue(**as_dict(self.nrf2_activation))

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class CFTRFunctionAssay(Assay):
    """
    Assay for measuring CFTR (Cystic Fibrosis Transmembrane Conductance Regulator) function. Informs on Key Event:
    "Decreased CFTR function" in cystic fibrosis-related AOPs.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = ASSAY_MICROSCHEMAS["CFTRFunctionAssay"]
    class_class_curie: ClassVar[str] = "assay_microschemas:CFTRFunctionAssay"
    class_name: ClassVar[str] = "CFTRFunctionAssay"
    class_model_uri: ClassVar[URIRef] = SOMA.CFTRFunctionAssay

    id: Union[str, CFTRFunctionAssayId] = None
    stimulation_agent: Optional[str] = None
    inhibitor_used: Optional[str] = None
    has_specified_output: Optional[Union[dict[Union[str, CFTRFunctionOutputId], Union[dict, "CFTRFunctionOutput"]], list[Union[dict, "CFTRFunctionOutput"]]]] = empty_dict()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, CFTRFunctionAssayId):
            self.id = CFTRFunctionAssayId(self.id)

        if self.stimulation_agent is not None and not isinstance(self.stimulation_agent, str):
            self.stimulation_agent = str(self.stimulation_agent)

        if self.inhibitor_used is not None and not isinstance(self.inhibitor_used, str):
            self.inhibitor_used = str(self.inhibitor_used)

        self._normalize_inlined_as_list(slot_name="has_specified_output", slot_type=CFTRFunctionOutput, key_name="id", keyed=True)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class CFTRFunctionOutput(AssayOutputMeasurement):
    """
    Measurement results from a CFTR function assay. Contains the measured values for CFTR-mediated chloride secretion,
    forskolin response, and related electrophysiology measurements.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = ASSAY_MICROSCHEMAS["CFTRFunctionOutput"]
    class_class_curie: ClassVar[str] = "assay_microschemas:CFTRFunctionOutput"
    class_name: ClassVar[str] = "CFTRFunctionOutput"
    class_model_uri: ClassVar[URIRef] = SOMA.CFTRFunctionOutput

    id: Union[str, CFTRFunctionOutputId] = None
    cftr_chloride_secretion: Optional[Union[dict, QuantityValue]] = None
    cftr_forskolin_response: Optional[Union[dict, QuantityValue]] = None
    inhibitor_sensitive_current: Optional[Union[dict, QuantityValue]] = None
    cftr_specific_current: Optional[Union[dict, QuantityValue]] = None
    sweat_chloride_concentration: Optional[Union[dict, QuantityValue]] = None
    nasal_potential_difference: Optional[Union[dict, QuantityValue]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, CFTRFunctionOutputId):
            self.id = CFTRFunctionOutputId(self.id)

        if self.cftr_chloride_secretion is not None and not isinstance(self.cftr_chloride_secretion, QuantityValue):
            self.cftr_chloride_secretion = QuantityValue(**as_dict(self.cftr_chloride_secretion))

        if self.cftr_forskolin_response is not None and not isinstance(self.cftr_forskolin_response, QuantityValue):
            self.cftr_forskolin_response = QuantityValue(**as_dict(self.cftr_forskolin_response))

        if self.inhibitor_sensitive_current is not None and not isinstance(self.inhibitor_sensitive_current, QuantityValue):
            self.inhibitor_sensitive_current = QuantityValue(**as_dict(self.inhibitor_sensitive_current))

        if self.cftr_specific_current is not None and not isinstance(self.cftr_specific_current, QuantityValue):
            self.cftr_specific_current = QuantityValue(**as_dict(self.cftr_specific_current))

        if self.sweat_chloride_concentration is not None and not isinstance(self.sweat_chloride_concentration, QuantityValue):
            self.sweat_chloride_concentration = QuantityValue(**as_dict(self.sweat_chloride_concentration))

        if self.nasal_potential_difference is not None and not isinstance(self.nasal_potential_difference, QuantityValue):
            self.nasal_potential_difference = QuantityValue(**as_dict(self.nasal_potential_difference))

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class EGFRSignalingAssay(Assay):
    """
    Assay for measuring EGFR phosphorylation and downstream signaling. Informs on Key Event: "EGFR activation" in
    mucus hypersecretion AOPs.
    IMPORTANT: EGFR phosphorylation is the MOST SPECIFIC evidence for activation. Downstream kinase data alone is
    insufficient - needs phosphorylation measure OR inhibitor reversal for strong evidence. Cell type matters due to
    receptor location in ALI cultures.
    TIER 1 slots (critical): egfr_phosphorylation with site specification.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = ASSAY_MICROSCHEMAS["EGFRSignalingAssay"]
    class_class_curie: ClassVar[str] = "assay_microschemas:EGFRSignalingAssay"
    class_name: ClassVar[str] = "EGFRSignalingAssay"
    class_model_uri: ClassVar[URIRef] = SOMA.EGFRSignalingAssay

    id: Union[str, EGFRSignalingAssayId] = None
    normalization_reference: Optional[str] = None
    phosphorylation_site: Optional[str] = None
    has_specified_output: Optional[Union[dict[Union[str, EGFRSignalingOutputId], Union[dict, "EGFRSignalingOutput"]], list[Union[dict, "EGFRSignalingOutput"]]]] = empty_dict()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, EGFRSignalingAssayId):
            self.id = EGFRSignalingAssayId(self.id)

        if self.normalization_reference is not None and not isinstance(self.normalization_reference, str):
            self.normalization_reference = str(self.normalization_reference)

        if self.phosphorylation_site is not None and not isinstance(self.phosphorylation_site, str):
            self.phosphorylation_site = str(self.phosphorylation_site)

        self._normalize_inlined_as_list(slot_name="has_specified_output", slot_type=EGFRSignalingOutput, key_name="id", keyed=True)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class EGFRSignalingOutput(AssayOutputMeasurement):
    """
    Measurement results from an EGFR signaling assay. Contains the measured values for EGFR phosphorylation, total
    protein, and downstream kinase activation.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = ASSAY_MICROSCHEMAS["EGFRSignalingOutput"]
    class_class_curie: ClassVar[str] = "assay_microschemas:EGFRSignalingOutput"
    class_name: ClassVar[str] = "EGFRSignalingOutput"
    class_model_uri: ClassVar[URIRef] = SOMA.EGFRSignalingOutput

    id: Union[str, EGFRSignalingOutputId] = None
    egfr_phosphorylation_y1068: Optional[Union[dict, QuantityValue]] = None
    egfr_phosphorylation_y1173: Optional[Union[dict, QuantityValue]] = None
    total_egfr_protein: Optional[Union[dict, QuantityValue]] = None
    downstream_kinase_activation: Optional[str] = None
    erk_phosphorylation: Optional[Union[dict, QuantityValue]] = None
    akt_phosphorylation: Optional[Union[dict, QuantityValue]] = None
    pathway_biomarkers: Optional[Union[str, list[str]]] = empty_list()
    egfr_ligand_expression: Optional[Union[dict, QuantityValue]] = None
    egfr_membrane_localization: Optional[Union[dict, QuantityValue]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, EGFRSignalingOutputId):
            self.id = EGFRSignalingOutputId(self.id)

        if self.egfr_phosphorylation_y1068 is not None and not isinstance(self.egfr_phosphorylation_y1068, QuantityValue):
            self.egfr_phosphorylation_y1068 = QuantityValue(**as_dict(self.egfr_phosphorylation_y1068))

        if self.egfr_phosphorylation_y1173 is not None and not isinstance(self.egfr_phosphorylation_y1173, QuantityValue):
            self.egfr_phosphorylation_y1173 = QuantityValue(**as_dict(self.egfr_phosphorylation_y1173))

        if self.total_egfr_protein is not None and not isinstance(self.total_egfr_protein, QuantityValue):
            self.total_egfr_protein = QuantityValue(**as_dict(self.total_egfr_protein))

        if self.downstream_kinase_activation is not None and not isinstance(self.downstream_kinase_activation, str):
            self.downstream_kinase_activation = str(self.downstream_kinase_activation)

        if self.erk_phosphorylation is not None and not isinstance(self.erk_phosphorylation, QuantityValue):
            self.erk_phosphorylation = QuantityValue(**as_dict(self.erk_phosphorylation))

        if self.akt_phosphorylation is not None and not isinstance(self.akt_phosphorylation, QuantityValue):
            self.akt_phosphorylation = QuantityValue(**as_dict(self.akt_phosphorylation))

        if not isinstance(self.pathway_biomarkers, list):
            self.pathway_biomarkers = [self.pathway_biomarkers] if self.pathway_biomarkers is not None else []
        self.pathway_biomarkers = [v if isinstance(v, str) else str(v) for v in self.pathway_biomarkers]

        if self.egfr_ligand_expression is not None and not isinstance(self.egfr_ligand_expression, QuantityValue):
            self.egfr_ligand_expression = QuantityValue(**as_dict(self.egfr_ligand_expression))

        if self.egfr_membrane_localization is not None and not isinstance(self.egfr_membrane_localization, QuantityValue):
            self.egfr_membrane_localization = QuantityValue(**as_dict(self.egfr_membrane_localization))

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class GobletCellAssay(Assay):
    """
    Assay for measuring goblet cell populations and mucin production. Informs on Key Event: "Goblet cell hyperplasia"
    or "Mucin hypersecretion".
    IMPORTANT per domain feedback: Need BOTH cell counts AND mucin secretion measurements - cells may stay same but
    secretion changes. AB-PAS staining common for visualizing goblet cells. Some secreted mucins not tethered to
    goblet cells.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = ASSAY_MICROSCHEMAS["GobletCellAssay"]
    class_class_curie: ClassVar[str] = "assay_microschemas:GobletCellAssay"
    class_name: ClassVar[str] = "GobletCellAssay"
    class_model_uri: ClassVar[URIRef] = SOMA.GobletCellAssay

    id: Union[str, GobletCellAssayId] = None
    has_specified_output: Optional[Union[dict[Union[str, GobletCellOutputId], Union[dict, "GobletCellOutput"]], list[Union[dict, "GobletCellOutput"]]]] = empty_dict()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, GobletCellAssayId):
            self.id = GobletCellAssayId(self.id)

        self._normalize_inlined_as_list(slot_name="has_specified_output", slot_type=GobletCellOutput, key_name="id", keyed=True)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class GobletCellOutput(AssayOutputMeasurement):
    """
    Measurement results from a goblet cell assay. Contains the measured values for goblet cell counts, mucin
    expression, and mucus properties.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = ASSAY_MICROSCHEMAS["GobletCellOutput"]
    class_class_curie: ClassVar[str] = "assay_microschemas:GobletCellOutput"
    class_name: ClassVar[str] = "GobletCellOutput"
    class_model_uri: ClassVar[URIRef] = SOMA.GobletCellOutput

    id: Union[str, GobletCellOutputId] = None
    goblet_cell_count: Optional[Union[dict, QuantityValue]] = None
    goblet_cell_percentage: Optional[Union[dict, QuantityValue]] = None
    muc5ac_mrna_expression: Optional[Union[dict, QuantityValue]] = None
    muc5ac_protein_expression: Optional[Union[dict, QuantityValue]] = None
    muc5b_mrna_expression: Optional[Union[dict, QuantityValue]] = None
    muc5b_protein_expression: Optional[Union[dict, QuantityValue]] = None
    muc5ac_muc5b_ratio: Optional[Union[dict, QuantityValue]] = None
    mucin_protein_concentration: Optional[Union[dict, QuantityValue]] = None
    mucin_secretion_rate: Optional[Union[dict, QuantityValue]] = None
    percent_solids: Optional[Union[dict, QuantityValue]] = None
    goblet_to_ciliated_ratio: Optional[Union[dict, QuantityValue]] = None
    mucus_viscosity: Optional[Union[dict, QuantityValue]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, GobletCellOutputId):
            self.id = GobletCellOutputId(self.id)

        if self.goblet_cell_count is not None and not isinstance(self.goblet_cell_count, QuantityValue):
            self.goblet_cell_count = QuantityValue(**as_dict(self.goblet_cell_count))

        if self.goblet_cell_percentage is not None and not isinstance(self.goblet_cell_percentage, QuantityValue):
            self.goblet_cell_percentage = QuantityValue(**as_dict(self.goblet_cell_percentage))

        if self.muc5ac_mrna_expression is not None and not isinstance(self.muc5ac_mrna_expression, QuantityValue):
            self.muc5ac_mrna_expression = QuantityValue(**as_dict(self.muc5ac_mrna_expression))

        if self.muc5ac_protein_expression is not None and not isinstance(self.muc5ac_protein_expression, QuantityValue):
            self.muc5ac_protein_expression = QuantityValue(**as_dict(self.muc5ac_protein_expression))

        if self.muc5b_mrna_expression is not None and not isinstance(self.muc5b_mrna_expression, QuantityValue):
            self.muc5b_mrna_expression = QuantityValue(**as_dict(self.muc5b_mrna_expression))

        if self.muc5b_protein_expression is not None and not isinstance(self.muc5b_protein_expression, QuantityValue):
            self.muc5b_protein_expression = QuantityValue(**as_dict(self.muc5b_protein_expression))

        if self.muc5ac_muc5b_ratio is not None and not isinstance(self.muc5ac_muc5b_ratio, QuantityValue):
            self.muc5ac_muc5b_ratio = QuantityValue(**as_dict(self.muc5ac_muc5b_ratio))

        if self.mucin_protein_concentration is not None and not isinstance(self.mucin_protein_concentration, QuantityValue):
            self.mucin_protein_concentration = QuantityValue(**as_dict(self.mucin_protein_concentration))

        if self.mucin_secretion_rate is not None and not isinstance(self.mucin_secretion_rate, QuantityValue):
            self.mucin_secretion_rate = QuantityValue(**as_dict(self.mucin_secretion_rate))

        if self.percent_solids is not None and not isinstance(self.percent_solids, QuantityValue):
            self.percent_solids = QuantityValue(**as_dict(self.percent_solids))

        if self.goblet_to_ciliated_ratio is not None and not isinstance(self.goblet_to_ciliated_ratio, QuantityValue):
            self.goblet_to_ciliated_ratio = QuantityValue(**as_dict(self.goblet_to_ciliated_ratio))

        if self.mucus_viscosity is not None and not isinstance(self.mucus_viscosity, QuantityValue):
            self.mucus_viscosity = QuantityValue(**as_dict(self.mucus_viscosity))

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class BALFSputumAssay(Assay):
    """
    Assay for measuring bronchoalveolar lavage fluid (BALF) or sputum composition. Informs on Key Event: "Airway
    inflammation" and provides evidence for inflammatory cell populations and cytokine levels.
    This assay is IN VIVO ONLY - requires samples from human or animal subjects.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = ASSAY_MICROSCHEMAS["BALFSputumAssay"]
    class_class_curie: ClassVar[str] = "assay_microschemas:BALFSputumAssay"
    class_name: ClassVar[str] = "BALFSputumAssay"
    class_model_uri: ClassVar[URIRef] = SOMA.BALFSputumAssay

    id: Union[str, BALFSputumAssayId] = None
    target_cell_type: Optional[Union[dict, CellTypeReference]] = None
    study_subject: Optional[Union[dict, InVivoSubject]] = None
    has_specified_output: Optional[Union[dict[Union[str, BALFSputumOutputId], Union[dict, "BALFSputumOutput"]], list[Union[dict, "BALFSputumOutput"]]]] = empty_dict()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, BALFSputumAssayId):
            self.id = BALFSputumAssayId(self.id)

        if self.target_cell_type is not None and not isinstance(self.target_cell_type, CellTypeReference):
            self.target_cell_type = CellTypeReference(**as_dict(self.target_cell_type))

        if self.study_subject is not None and not isinstance(self.study_subject, InVivoSubject):
            self.study_subject = InVivoSubject(**as_dict(self.study_subject))

        self._normalize_inlined_as_list(slot_name="has_specified_output", slot_type=BALFSputumOutput, key_name="id", keyed=True)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class BALFSputumOutput(AssayOutputMeasurement):
    """
    Measurement results from a BALF/sputum assay. Contains inflammatory cell differentials, cytokine concentrations,
    and microbiome metrics.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = ASSAY_MICROSCHEMAS["BALFSputumOutput"]
    class_class_curie: ClassVar[str] = "assay_microschemas:BALFSputumOutput"
    class_name: ClassVar[str] = "BALFSputumOutput"
    class_model_uri: ClassVar[URIRef] = SOMA.BALFSputumOutput

    id: Union[str, BALFSputumOutputId] = None
    neutrophil_percentage: Optional[Union[dict, QuantityValue]] = None
    eosinophil_percentage: Optional[Union[dict, QuantityValue]] = None
    macrophage_percentage: Optional[Union[dict, QuantityValue]] = None
    lymphocyte_percentage: Optional[Union[dict, QuantityValue]] = None
    total_cell_count: Optional[Union[dict, QuantityValue]] = None
    il6_concentration: Optional[Union[dict, QuantityValue]] = None
    il8_concentration: Optional[Union[dict, QuantityValue]] = None
    tnf_alpha_concentration: Optional[Union[dict, QuantityValue]] = None
    il1_beta_concentration: Optional[Union[dict, QuantityValue]] = None
    total_protein_concentration: Optional[Union[dict, QuantityValue]] = None
    alpha_diversity: Optional[Union[dict, QuantityValue]] = None
    beta_diversity: Optional[Union[dict, QuantityValue]] = None
    bacterial_load: Optional[Union[dict, QuantityValue]] = None
    cell_free_dna: Optional[Union[dict, QuantityValue]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, BALFSputumOutputId):
            self.id = BALFSputumOutputId(self.id)

        if self.neutrophil_percentage is not None and not isinstance(self.neutrophil_percentage, QuantityValue):
            self.neutrophil_percentage = QuantityValue(**as_dict(self.neutrophil_percentage))

        if self.eosinophil_percentage is not None and not isinstance(self.eosinophil_percentage, QuantityValue):
            self.eosinophil_percentage = QuantityValue(**as_dict(self.eosinophil_percentage))

        if self.macrophage_percentage is not None and not isinstance(self.macrophage_percentage, QuantityValue):
            self.macrophage_percentage = QuantityValue(**as_dict(self.macrophage_percentage))

        if self.lymphocyte_percentage is not None and not isinstance(self.lymphocyte_percentage, QuantityValue):
            self.lymphocyte_percentage = QuantityValue(**as_dict(self.lymphocyte_percentage))

        if self.total_cell_count is not None and not isinstance(self.total_cell_count, QuantityValue):
            self.total_cell_count = QuantityValue(**as_dict(self.total_cell_count))

        if self.il6_concentration is not None and not isinstance(self.il6_concentration, QuantityValue):
            self.il6_concentration = QuantityValue(**as_dict(self.il6_concentration))

        if self.il8_concentration is not None and not isinstance(self.il8_concentration, QuantityValue):
            self.il8_concentration = QuantityValue(**as_dict(self.il8_concentration))

        if self.tnf_alpha_concentration is not None and not isinstance(self.tnf_alpha_concentration, QuantityValue):
            self.tnf_alpha_concentration = QuantityValue(**as_dict(self.tnf_alpha_concentration))

        if self.il1_beta_concentration is not None and not isinstance(self.il1_beta_concentration, QuantityValue):
            self.il1_beta_concentration = QuantityValue(**as_dict(self.il1_beta_concentration))

        if self.total_protein_concentration is not None and not isinstance(self.total_protein_concentration, QuantityValue):
            self.total_protein_concentration = QuantityValue(**as_dict(self.total_protein_concentration))

        if self.alpha_diversity is not None and not isinstance(self.alpha_diversity, QuantityValue):
            self.alpha_diversity = QuantityValue(**as_dict(self.alpha_diversity))

        if self.beta_diversity is not None and not isinstance(self.beta_diversity, QuantityValue):
            self.beta_diversity = QuantityValue(**as_dict(self.beta_diversity))

        if self.bacterial_load is not None and not isinstance(self.bacterial_load, QuantityValue):
            self.bacterial_load = QuantityValue(**as_dict(self.bacterial_load))

        if self.cell_free_dna is not None and not isinstance(self.cell_free_dna, QuantityValue):
            self.cell_free_dna = QuantityValue(**as_dict(self.cell_free_dna))

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class LungFunctionAssay(Assay):
    """
    Clinical assay for measuring lung function. Informs on Adverse Outcome: "Decreased lung function" - the composite
    clinical outcome.
    IMPORTANT per domain feedback: - Subject characteristics (sex, species, age, height) are critical -
    often reported as % of predicted baseline
    - Reference dataset (GLI-2012 for humans) is essential for interpretation - Hemoglobin levels pair with DLCO
    measurements - Recent respiratory illness affects spirometry results
    TIER 1 slots (critical): fev1, fvc, subject_characteristics, reference_dataset. This assay is IN VIVO ONLY.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = ASSAY_MICROSCHEMAS["LungFunctionAssay"]
    class_class_curie: ClassVar[str] = "assay_microschemas:LungFunctionAssay"
    class_name: ClassVar[str] = "LungFunctionAssay"
    class_model_uri: ClassVar[URIRef] = SOMA.LungFunctionAssay

    id: Union[str, LungFunctionAssayId] = None
    reference_dataset: Optional[str] = None
    hemoglobin_level: Optional[Union[dict, QuantityValue]] = None
    recent_respiratory_illness: Optional[str] = None
    study_subject: Optional[Union[dict, InVivoSubject]] = None
    has_specified_output: Optional[Union[dict[Union[str, LungFunctionOutputId], Union[dict, "LungFunctionOutput"]], list[Union[dict, "LungFunctionOutput"]]]] = empty_dict()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, LungFunctionAssayId):
            self.id = LungFunctionAssayId(self.id)

        if self.reference_dataset is not None and not isinstance(self.reference_dataset, str):
            self.reference_dataset = str(self.reference_dataset)

        if self.hemoglobin_level is not None and not isinstance(self.hemoglobin_level, QuantityValue):
            self.hemoglobin_level = QuantityValue(**as_dict(self.hemoglobin_level))

        if self.recent_respiratory_illness is not None and not isinstance(self.recent_respiratory_illness, str):
            self.recent_respiratory_illness = str(self.recent_respiratory_illness)

        if self.study_subject is not None and not isinstance(self.study_subject, InVivoSubject):
            self.study_subject = InVivoSubject(**as_dict(self.study_subject))

        self._normalize_inlined_as_list(slot_name="has_specified_output", slot_type=LungFunctionOutput, key_name="id", keyed=True)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class LungFunctionOutput(AssayOutputMeasurement):
    """
    Measurement results from a lung function assay. Contains spirometry measurements, diffusing capacity, and related
    clinical metrics.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = ASSAY_MICROSCHEMAS["LungFunctionOutput"]
    class_class_curie: ClassVar[str] = "assay_microschemas:LungFunctionOutput"
    class_name: ClassVar[str] = "LungFunctionOutput"
    class_model_uri: ClassVar[URIRef] = SOMA.LungFunctionOutput

    id: Union[str, LungFunctionOutputId] = None
    fev1: Optional[Union[dict, QuantityValue]] = None
    fvc: Optional[Union[dict, QuantityValue]] = None
    fev1_fvc_ratio: Optional[Union[dict, QuantityValue]] = None
    feno: Optional[Union[dict, QuantityValue]] = None
    decline_rate: Optional[Union[dict, QuantityValue]] = None
    bronchodilator_response: Optional[Union[dict, QuantityValue]] = None
    dlco: Optional[Union[dict, QuantityValue]] = None
    peak_expiratory_flow: Optional[Union[dict, QuantityValue]] = None
    fef25_75: Optional[Union[dict, QuantityValue]] = None
    total_lung_capacity: Optional[Union[dict, QuantityValue]] = None
    functional_residual_capacity: Optional[Union[dict, QuantityValue]] = None
    residual_volume: Optional[Union[dict, QuantityValue]] = None
    lung_compliance: Optional[Union[dict, QuantityValue]] = None
    lung_elastance: Optional[Union[dict, QuantityValue]] = None
    lung_resistance: Optional[Union[dict, QuantityValue]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, LungFunctionOutputId):
            self.id = LungFunctionOutputId(self.id)

        if self.fev1 is not None and not isinstance(self.fev1, QuantityValue):
            self.fev1 = QuantityValue(**as_dict(self.fev1))

        if self.fvc is not None and not isinstance(self.fvc, QuantityValue):
            self.fvc = QuantityValue(**as_dict(self.fvc))

        if self.fev1_fvc_ratio is not None and not isinstance(self.fev1_fvc_ratio, QuantityValue):
            self.fev1_fvc_ratio = QuantityValue(**as_dict(self.fev1_fvc_ratio))

        if self.feno is not None and not isinstance(self.feno, QuantityValue):
            self.feno = QuantityValue(**as_dict(self.feno))

        if self.decline_rate is not None and not isinstance(self.decline_rate, QuantityValue):
            self.decline_rate = QuantityValue(**as_dict(self.decline_rate))

        if self.bronchodilator_response is not None and not isinstance(self.bronchodilator_response, QuantityValue):
            self.bronchodilator_response = QuantityValue(**as_dict(self.bronchodilator_response))

        if self.dlco is not None and not isinstance(self.dlco, QuantityValue):
            self.dlco = QuantityValue(**as_dict(self.dlco))

        if self.peak_expiratory_flow is not None and not isinstance(self.peak_expiratory_flow, QuantityValue):
            self.peak_expiratory_flow = QuantityValue(**as_dict(self.peak_expiratory_flow))

        if self.fef25_75 is not None and not isinstance(self.fef25_75, QuantityValue):
            self.fef25_75 = QuantityValue(**as_dict(self.fef25_75))

        if self.total_lung_capacity is not None and not isinstance(self.total_lung_capacity, QuantityValue):
            self.total_lung_capacity = QuantityValue(**as_dict(self.total_lung_capacity))

        if self.functional_residual_capacity is not None and not isinstance(self.functional_residual_capacity, QuantityValue):
            self.functional_residual_capacity = QuantityValue(**as_dict(self.functional_residual_capacity))

        if self.residual_volume is not None and not isinstance(self.residual_volume, QuantityValue):
            self.residual_volume = QuantityValue(**as_dict(self.residual_volume))

        if self.lung_compliance is not None and not isinstance(self.lung_compliance, QuantityValue):
            self.lung_compliance = QuantityValue(**as_dict(self.lung_compliance))

        if self.lung_elastance is not None and not isinstance(self.lung_elastance, QuantityValue):
            self.lung_elastance = QuantityValue(**as_dict(self.lung_elastance))

        if self.lung_resistance is not None and not isinstance(self.lung_resistance, QuantityValue):
            self.lung_resistance = QuantityValue(**as_dict(self.lung_resistance))

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class FoxJExpressionAssay(Assay):
    """
    Assay for measuring FoxJ1 expression related to ciliogenesis. Informs on Key Event: "Altered ciliogenesis" in
    respiratory AOPs. FoxJ1 is a master transcription factor for motile cilia.
    This assay is primarily IN VITRO focused.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = ASSAY_MICROSCHEMAS["FoxJExpressionAssay"]
    class_class_curie: ClassVar[str] = "assay_microschemas:FoxJExpressionAssay"
    class_name: ClassVar[str] = "FoxJExpressionAssay"
    class_model_uri: ClassVar[URIRef] = SOMA.FoxJExpressionAssay

    id: Union[str, FoxJExpressionAssayId] = None
    has_specified_output: Optional[Union[dict[Union[str, FoxJExpressionOutputId], Union[dict, "FoxJExpressionOutput"]], list[Union[dict, "FoxJExpressionOutput"]]]] = empty_dict()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, FoxJExpressionAssayId):
            self.id = FoxJExpressionAssayId(self.id)

        self._normalize_inlined_as_list(slot_name="has_specified_output", slot_type=FoxJExpressionOutput, key_name="id", keyed=True)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class FoxJExpressionOutput(AssayOutputMeasurement):
    """
    Measurement results from a FoxJ1 expression assay. Contains the measured values for FoxJ1 mRNA, protein, and
    cellular localization.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = ASSAY_MICROSCHEMAS["FoxJExpressionOutput"]
    class_class_curie: ClassVar[str] = "assay_microschemas:FoxJExpressionOutput"
    class_name: ClassVar[str] = "FoxJExpressionOutput"
    class_model_uri: ClassVar[URIRef] = SOMA.FoxJExpressionOutput

    id: Union[str, FoxJExpressionOutputId] = None
    foxj1_mrna_expression: Optional[Union[dict, QuantityValue]] = None
    foxj1_protein_expression: Optional[Union[dict, QuantityValue]] = None
    foxj1_positive_cell_percentage: Optional[Union[dict, QuantityValue]] = None
    foxj1_nuclear_localization: Optional[Union[dict, QuantityValue]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, FoxJExpressionOutputId):
            self.id = FoxJExpressionOutputId(self.id)

        if self.foxj1_mrna_expression is not None and not isinstance(self.foxj1_mrna_expression, QuantityValue):
            self.foxj1_mrna_expression = QuantityValue(**as_dict(self.foxj1_mrna_expression))

        if self.foxj1_protein_expression is not None and not isinstance(self.foxj1_protein_expression, QuantityValue):
            self.foxj1_protein_expression = QuantityValue(**as_dict(self.foxj1_protein_expression))

        if self.foxj1_positive_cell_percentage is not None and not isinstance(self.foxj1_positive_cell_percentage, QuantityValue):
            self.foxj1_positive_cell_percentage = QuantityValue(**as_dict(self.foxj1_positive_cell_percentage))

        if self.foxj1_nuclear_localization is not None and not isinstance(self.foxj1_nuclear_localization, QuantityValue):
            self.foxj1_nuclear_localization = QuantityValue(**as_dict(self.foxj1_nuclear_localization))

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class GeneExpressionAssay(Assay):
    """
    General assay for gene expression measurements. Renamed from TranscriptionFactorExpressionMeasurement per domain
    feedback - gene expression is more commonly the primary output.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = ASSAY_MICROSCHEMAS["GeneExpressionAssay"]
    class_class_curie: ClassVar[str] = "assay_microschemas:GeneExpressionAssay"
    class_name: ClassVar[str] = "GeneExpressionAssay"
    class_model_uri: ClassVar[URIRef] = SOMA.GeneExpressionAssay

    id: Union[str, GeneExpressionAssayId] = None
    target_gene: Optional[Union[str, URIorCURIE]] = None
    gene_expression_method: Optional[str] = None
    normalization_reference: Optional[str] = None
    has_specified_output: Optional[Union[dict[Union[str, GeneExpressionOutputId], Union[dict, "GeneExpressionOutput"]], list[Union[dict, "GeneExpressionOutput"]]]] = empty_dict()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, GeneExpressionAssayId):
            self.id = GeneExpressionAssayId(self.id)

        if self.target_gene is not None and not isinstance(self.target_gene, URIorCURIE):
            self.target_gene = URIorCURIE(self.target_gene)

        if self.gene_expression_method is not None and not isinstance(self.gene_expression_method, str):
            self.gene_expression_method = str(self.gene_expression_method)

        if self.normalization_reference is not None and not isinstance(self.normalization_reference, str):
            self.normalization_reference = str(self.normalization_reference)

        self._normalize_inlined_as_list(slot_name="has_specified_output", slot_type=GeneExpressionOutput, key_name="id", keyed=True)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class GeneExpressionOutput(AssayOutputMeasurement):
    """
    Measurement results from a gene expression assay. Contains the measured values for mRNA level, protein level, and
    positive cell percentage.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = ASSAY_MICROSCHEMAS["GeneExpressionOutput"]
    class_class_curie: ClassVar[str] = "assay_microschemas:GeneExpressionOutput"
    class_name: ClassVar[str] = "GeneExpressionOutput"
    class_model_uri: ClassVar[URIRef] = SOMA.GeneExpressionOutput

    id: Union[str, GeneExpressionOutputId] = None
    mrna_level: Optional[Union[dict, QuantityValue]] = None
    protein_level: Optional[Union[dict, QuantityValue]] = None
    percentage_positive_cells: Optional[Union[dict, QuantityValue]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, GeneExpressionOutputId):
            self.id = GeneExpressionOutputId(self.id)

        if self.mrna_level is not None and not isinstance(self.mrna_level, QuantityValue):
            self.mrna_level = QuantityValue(**as_dict(self.mrna_level))

        if self.protein_level is not None and not isinstance(self.protein_level, QuantityValue):
            self.protein_level = QuantityValue(**as_dict(self.protein_level))

        if self.percentage_positive_cells is not None and not isinstance(self.percentage_positive_cells, QuantityValue):
            self.percentage_positive_cells = QuantityValue(**as_dict(self.percentage_positive_cells))

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class ComputationalModel(NamedThing):
    """
    A mathematical or computational model as a tool: MPPD, HTTK, a reverse-dosimetry calculation. Defined once per
    tool (and version), then referenced by every ModelExecution that runs it. The version matters because a modeled
    value's meaning depends on it; the default_parameters list records the values the tool silently assumes, so that
    "default settings were used" in a paper can be resolved to actual numbers without a literature hunt.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = DOSIMETRY["ComputationalModel"]
    class_class_curie: ClassVar[str] = "dosimetry:ComputationalModel"
    class_name: ClassVar[str] = "ComputationalModel"
    class_model_uri: ClassVar[URIRef] = SOMA.ComputationalModel

    id: Union[str, ComputationalModelId] = None
    model_type: Optional[Union[str, "ModelTypeEnum"]] = None
    model_version: Optional[str] = None
    model_citation: Optional[str] = None
    default_parameters: Optional[Union[Union[dict, "ModelParameter"], list[Union[dict, "ModelParameter"]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, ComputationalModelId):
            self.id = ComputationalModelId(self.id)

        if self.model_type is not None and not isinstance(self.model_type, ModelTypeEnum):
            self.model_type = ModelTypeEnum(self.model_type)

        if self.model_version is not None and not isinstance(self.model_version, str):
            self.model_version = str(self.model_version)

        if self.model_citation is not None and not isinstance(self.model_citation, str):
            self.model_citation = str(self.model_citation)

        if not isinstance(self.default_parameters, list):
            self.default_parameters = [self.default_parameters] if self.default_parameters is not None else []
        self.default_parameters = [v if isinstance(v, ModelParameter) else ModelParameter(**as_dict(v)) for v in self.default_parameters]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class ModelExecution(NamedThing):
    """
    One run of a ComputationalModel: the record that makes a calculated dose value reusable. Takes a study subject and
    an exposure condition as input; yields dose outputs and/or a translated exposure condition and subject (e.g., the
    human-equivalent exposure for a rat study). Carries the run's parameters (each with a provenance label saying
    whether it was reported, measured, assumed, a model default, inferred, or a constant) and its stated assumptions.
    Forward and reverse dosimetry are different applications of the same model, so direction belongs here, in the
    run's name/description, not in the model. Not an Assay (it measures nothing, and not every run informs a key
    event) and not a Protocol (assays follow protocols) - but an assay may use one.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = DOSIMETRY["ModelExecution"]
    class_class_curie: ClassVar[str] = "dosimetry:ModelExecution"
    class_name: ClassVar[str] = "ModelExecution"
    class_model_uri: ClassVar[URIRef] = SOMA.ModelExecution

    id: Union[str, ModelExecutionId] = None
    uses_model: Optional[Union[str, ComputationalModelId]] = None
    input_study_subject: Optional[Union[dict, StudySubject]] = None
    input_exposure_condition: Optional[Union[dict, "DosimetryExposureCondition"]] = None
    output_study_subject: Optional[Union[dict, StudySubject]] = None
    output_exposure_condition: Optional[Union[dict, "DosimetryExposureCondition"]] = None
    model_parameters: Optional[Union[Union[dict, "ModelParameter"], list[Union[dict, "ModelParameter"]]]] = empty_list()
    model_assumptions: Optional[Union[Union[dict, "ModelAssumption"], list[Union[dict, "ModelAssumption"]]]] = empty_list()
    dose_outputs: Optional[Union[Union[dict, "DoseMeasurement"], list[Union[dict, "DoseMeasurement"]]]] = empty_list()
    evidence: Optional[Union[Union[dict, EvidenceItem], list[Union[dict, EvidenceItem]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, ModelExecutionId):
            self.id = ModelExecutionId(self.id)

        if self.uses_model is not None and not isinstance(self.uses_model, ComputationalModelId):
            self.uses_model = ComputationalModelId(self.uses_model)

        if self.input_study_subject is not None and not isinstance(self.input_study_subject, StudySubject):
            self.input_study_subject = StudySubject(**as_dict(self.input_study_subject))

        if self.input_exposure_condition is not None and not isinstance(self.input_exposure_condition, DosimetryExposureCondition):
            self.input_exposure_condition = DosimetryExposureCondition(**as_dict(self.input_exposure_condition))

        if self.output_study_subject is not None and not isinstance(self.output_study_subject, StudySubject):
            self.output_study_subject = StudySubject(**as_dict(self.output_study_subject))

        if self.output_exposure_condition is not None and not isinstance(self.output_exposure_condition, DosimetryExposureCondition):
            self.output_exposure_condition = DosimetryExposureCondition(**as_dict(self.output_exposure_condition))

        if not isinstance(self.model_parameters, list):
            self.model_parameters = [self.model_parameters] if self.model_parameters is not None else []
        self.model_parameters = [v if isinstance(v, ModelParameter) else ModelParameter(**as_dict(v)) for v in self.model_parameters]

        if not isinstance(self.model_assumptions, list):
            self.model_assumptions = [self.model_assumptions] if self.model_assumptions is not None else []
        self.model_assumptions = [v if isinstance(v, ModelAssumption) else ModelAssumption(**as_dict(v)) for v in self.model_assumptions]

        if not isinstance(self.dose_outputs, list):
            self.dose_outputs = [self.dose_outputs] if self.dose_outputs is not None else []
        self.dose_outputs = [v if isinstance(v, DoseMeasurement) else DoseMeasurement(**as_dict(v)) for v in self.dose_outputs]

        if not isinstance(self.evidence, list):
            self.evidence = [self.evidence] if self.evidence is not None else []
        self.evidence = [v if isinstance(v, EvidenceItem) else EvidenceItem(**as_dict(v)) for v in self.evidence]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class ModelParameter(YAMLRoot):
    """
    One input value a model run used, with the provenance label that the working group agreed matters most: was this
    value reported in the source, directly measured, calculated, assumed, a model default, inferred, a constant, or a
    reference value? sensitivity_rank lets subject-matter experts flag the parameters that move the output most, so
    extraction effort goes where it changes conclusions.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = DOSIMETRY["ModelParameter"]
    class_class_curie: ClassVar[str] = "dosimetry:ModelParameter"
    class_name: ClassVar[str] = "ModelParameter"
    class_model_uri: ClassVar[URIRef] = SOMA.ModelParameter

    parameter_name: Optional[str] = None
    parameter_value: Optional[Union[dict, QuantityValue]] = None
    value_provenance: Optional[Union[str, "ValueProvenanceEnum"]] = None
    provenance_source: Optional[str] = None
    sensitivity_rank: Optional[int] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.parameter_name is not None and not isinstance(self.parameter_name, str):
            self.parameter_name = str(self.parameter_name)

        if self.parameter_value is not None and not isinstance(self.parameter_value, QuantityValue):
            self.parameter_value = QuantityValue(**as_dict(self.parameter_value))

        if self.value_provenance is not None and not isinstance(self.value_provenance, ValueProvenanceEnum):
            self.value_provenance = ValueProvenanceEnum(self.value_provenance)

        if self.provenance_source is not None and not isinstance(self.provenance_source, str):
            self.provenance_source = str(self.provenance_source)

        if self.sensitivity_rank is not None and not isinstance(self.sensitivity_rank, int):
            self.sensitivity_rank = int(self.sensitivity_rank)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class ModelAssumption(YAMLRoot):
    """
    One stated (or reconstructed) assumption behind a model run that is not a single numeric parameter: "subjects are
    obligate nasal breathers", "steady-state ventilation", "spherical particles". Never apply the negative - an
    unmentioned value is recorded as a ModelParameter with value_provenance MODEL_DEFAULT or INFERRED, not silently
    promoted to an assumption here.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = DOSIMETRY["ModelAssumption"]
    class_class_curie: ClassVar[str] = "dosimetry:ModelAssumption"
    class_name: ClassVar[str] = "ModelAssumption"
    class_model_uri: ClassVar[URIRef] = SOMA.ModelAssumption

    assumption_statement: Optional[str] = None
    assumption_basis: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.assumption_statement is not None and not isinstance(self.assumption_statement, str):
            self.assumption_statement = str(self.assumption_statement)

        if self.assumption_basis is not None and not isinstance(self.assumption_basis, str):
            self.assumption_basis = str(self.assumption_basis)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class DoseMeasurement(YAMLRoot):
    """
    One dose quantity a model run produced (or a paper reported). dose_quantity_type names WHICH dose this is -
    inhaled, deposited, retained, or delivered - because those four are different numbers with different meanings.
    respiratory_region and normalization_basis qualify where and per-what the dose applies.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = DOSIMETRY["DoseMeasurement"]
    class_class_curie: ClassVar[str] = "dosimetry:DoseMeasurement"
    class_name: ClassVar[str] = "DoseMeasurement"
    class_model_uri: ClassVar[URIRef] = SOMA.DoseMeasurement

    dose_quantity_type: Optional[Union[str, "DoseQuantityEnum"]] = None
    dose_value: Optional[Union[dict, QuantityValue]] = None
    respiratory_region: Optional[str] = None
    normalization_basis: Optional[str] = None
    dose_time_point: Optional[Union[dict, QuantityValue]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.dose_quantity_type is not None and not isinstance(self.dose_quantity_type, DoseQuantityEnum):
            self.dose_quantity_type = DoseQuantityEnum(self.dose_quantity_type)

        if self.dose_value is not None and not isinstance(self.dose_value, QuantityValue):
            self.dose_value = QuantityValue(**as_dict(self.dose_value))

        if self.respiratory_region is not None and not isinstance(self.respiratory_region, str):
            self.respiratory_region = str(self.respiratory_region)

        if self.normalization_basis is not None and not isinstance(self.normalization_basis, str):
            self.normalization_basis = str(self.normalization_basis)

        if self.dose_time_point is not None and not isinstance(self.dose_time_point, QuantityValue):
            self.dose_time_point = QuantityValue(**as_dict(self.dose_time_point))

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class DosimetryExposureCondition(ExposureCondition):
    """
    An ExposureCondition extended with the inhalation fields that OECD TG 412/413 and GD 39 section 6.2 require and
    MPPD consumes, grouped per Jarabek (Dec 2026) as "test atmosphere generation and characterization" plus "exposure
    regimen". Includes the three sampling fields identified as gaps by Ceger (Dec 2026): sampling frequency, duration,
    and efficiency. Everything inherited from ExposureCondition (agent, concentration, duration, timing) keeps its
    existing meaning.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = DOSIMETRY["DosimetryExposureCondition"]
    class_class_curie: ClassVar[str] = "dosimetry:DosimetryExposureCondition"
    class_name: ClassVar[str] = "DosimetryExposureCondition"
    class_model_uri: ClassVar[URIRef] = SOMA.DosimetryExposureCondition

    id: Union[str, DosimetryExposureConditionId] = None
    exposure_generation_method: Optional[str] = None
    exposure_system_type: Optional[str] = None
    exposure_configuration: Optional[Union[str, "ExposureConfigurationEnum"]] = None
    concentration_metric: Optional[Union[str, "ConcentrationMetricEnum"]] = None
    concentration_measurement_method: Optional[Union[str, "ConcentrationMeasurementMethodEnum"]] = None
    concentration_measurement_location: Optional[str] = None
    breathing_zone_concentration: Optional[Union[dict, QuantityValue]] = None
    mmad: Optional[Union[dict, QuantityValue]] = None
    gsd: Optional[float] = None
    particle_density: Optional[Union[dict, QuantityValue]] = None
    particle_hygroscopicity: Optional[str] = None
    sampling_frequency: Optional[str] = None
    sampling_duration: Optional[Union[dict, QuantityValue]] = None
    sampling_efficiency: Optional[str] = None
    exposure_hours_per_day: Optional[Union[dict, QuantityValue]] = None
    exposure_days_per_week: Optional[Union[dict, QuantityValue]] = None
    exposure_total_duration: Optional[Union[dict, QuantityValue]] = None
    post_exposure_period: Optional[Union[dict, QuantityValue]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, DosimetryExposureConditionId):
            self.id = DosimetryExposureConditionId(self.id)

        if self.exposure_generation_method is not None and not isinstance(self.exposure_generation_method, str):
            self.exposure_generation_method = str(self.exposure_generation_method)

        if self.exposure_system_type is not None and not isinstance(self.exposure_system_type, str):
            self.exposure_system_type = str(self.exposure_system_type)

        if self.exposure_configuration is not None and not isinstance(self.exposure_configuration, ExposureConfigurationEnum):
            self.exposure_configuration = ExposureConfigurationEnum(self.exposure_configuration)

        if self.concentration_metric is not None and not isinstance(self.concentration_metric, ConcentrationMetricEnum):
            self.concentration_metric = ConcentrationMetricEnum(self.concentration_metric)

        if self.concentration_measurement_method is not None and not isinstance(self.concentration_measurement_method, ConcentrationMeasurementMethodEnum):
            self.concentration_measurement_method = ConcentrationMeasurementMethodEnum(self.concentration_measurement_method)

        if self.concentration_measurement_location is not None and not isinstance(self.concentration_measurement_location, str):
            self.concentration_measurement_location = str(self.concentration_measurement_location)

        if self.breathing_zone_concentration is not None and not isinstance(self.breathing_zone_concentration, QuantityValue):
            self.breathing_zone_concentration = QuantityValue(**as_dict(self.breathing_zone_concentration))

        if self.mmad is not None and not isinstance(self.mmad, QuantityValue):
            self.mmad = QuantityValue(**as_dict(self.mmad))

        if self.gsd is not None and not isinstance(self.gsd, float):
            self.gsd = float(self.gsd)

        if self.particle_density is not None and not isinstance(self.particle_density, QuantityValue):
            self.particle_density = QuantityValue(**as_dict(self.particle_density))

        if self.particle_hygroscopicity is not None and not isinstance(self.particle_hygroscopicity, str):
            self.particle_hygroscopicity = str(self.particle_hygroscopicity)

        if self.sampling_frequency is not None and not isinstance(self.sampling_frequency, str):
            self.sampling_frequency = str(self.sampling_frequency)

        if self.sampling_duration is not None and not isinstance(self.sampling_duration, QuantityValue):
            self.sampling_duration = QuantityValue(**as_dict(self.sampling_duration))

        if self.sampling_efficiency is not None and not isinstance(self.sampling_efficiency, str):
            self.sampling_efficiency = str(self.sampling_efficiency)

        if self.exposure_hours_per_day is not None and not isinstance(self.exposure_hours_per_day, QuantityValue):
            self.exposure_hours_per_day = QuantityValue(**as_dict(self.exposure_hours_per_day))

        if self.exposure_days_per_week is not None and not isinstance(self.exposure_days_per_week, QuantityValue):
            self.exposure_days_per_week = QuantityValue(**as_dict(self.exposure_days_per_week))

        if self.exposure_total_duration is not None and not isinstance(self.exposure_total_duration, QuantityValue):
            self.exposure_total_duration = QuantityValue(**as_dict(self.exposure_total_duration))

        if self.post_exposure_period is not None and not isinstance(self.post_exposure_period, QuantityValue):
            self.post_exposure_period = QuantityValue(**as_dict(self.post_exposure_period))

        super().__post_init__(**kwargs)


# Enumerations
class EvidenceItemSupportEnum(EnumDefinitionImpl):
    """
    Which way the cited evidence points relative to the claim. Direction only — it says nothing about how strong the
    evidence is.
    """
    SUPPORT = PermissibleValue(
        text="SUPPORT",
        title="Supports",
        description="The quoted evidence supports the claim")
    REFUTE = PermissibleValue(
        text="REFUTE",
        title="Refutes",
        description="The quoted evidence contradicts the claim")
    NO_EVIDENCE = PermissibleValue(
        text="NO_EVIDENCE",
        title="No evidence",
        description="The cited publication turned out not to contain evidence relevant to the claim")

    _defn = EnumDefinition(
        name="EvidenceItemSupportEnum",
        description="""Which way the cited evidence points relative to the claim. Direction only — it says nothing about how strong the evidence is.""",
    )

class ArticleSectionEnum(EnumDefinitionImpl):
    """
    The section of a publication a piece of extracted data came from. Matches the standard structure of a research
    article; use figure_caption or table when the quote is the caption/legend text itself rather than narrative prose.
    """
    abstract = PermissibleValue(
        text="abstract",
        title="Abstract",
        description="The paper's abstract")
    introduction = PermissibleValue(
        text="introduction",
        title="Introduction",
        description="Introduction or background section")
    methods = PermissibleValue(
        text="methods",
        title="Methods",
        description="""Materials and methods. Doses and conditions quoted from here describe how the experiment was set up (or how reagents were stored), not necessarily what was tested — prefer Results-cited values when both exist.""")
    results = PermissibleValue(
        text="results",
        title="Results",
        description="Results section, including combined results-and-discussion sections")
    discussion = PermissibleValue(
        text="discussion",
        title="Discussion",
        description="Discussion or conclusions section")
    figure_caption = PermissibleValue(
        text="figure_caption",
        title="Figure caption",
        description="The caption/legend text of a figure. Pair with figure_reference to name which figure.")
    table = PermissibleValue(
        text="table",
        title="Table",
        description="A table or its caption. Pair with figure_reference to name which table.")
    supplementary = PermissibleValue(
        text="supplementary",
        title="Supplementary material",
        description="Supplementary text, figures, or tables")

    _defn = EnumDefinition(
        name="ArticleSectionEnum",
        description="""The section of a publication a piece of extracted data came from. Matches the standard structure of a research article; use figure_caption or table when the quote is the caption/legend text itself rather than narrative prose.""",
    )

class EvidenceSourceEnum(EnumDefinitionImpl):
    """
    The kind of study the cited publication reports.
    """
    HUMAN_CLINICAL = PermissibleValue(
        text="HUMAN_CLINICAL",
        title="Human clinical",
        description="Human observations: patients, cohorts, case reports, clinical trials, epidemiology")
    MODEL_ORGANISM = PermissibleValue(
        text="MODEL_ORGANISM",
        title="Model organism",
        description="In vivo animal evidence: mouse, rat, other non-human animal models")
    IN_VITRO = PermissibleValue(
        text="IN_VITRO",
        title="In vitro / ex vivo",
        description="Cell culture, air-liquid interface cultures, organoids, tissue slices, biochemical assays")
    COMPUTATIONAL = PermissibleValue(
        text="COMPUTATIONAL",
        title="Computational",
        description="In silico or modeling studies, even when they use clinical data as input")
    OTHER = PermissibleValue(
        text="OTHER",
        title="Other",
        description="Evidence not fitting the categories above")

    _defn = EnumDefinition(
        name="EvidenceSourceEnum",
        description="The kind of study the cited publication reports.",
    )

class BiologicalActionEnum(EnumDefinitionImpl):
    """
    Types of biological changes or actions in key events.
    """
    increased = PermissibleValue(
        text="increased",
        description="Increased level or activity")
    decreased = PermissibleValue(
        text="decreased",
        description="Decreased level or activity")
    altered = PermissibleValue(
        text="altered",
        description="Altered function or state (not quantitative)")
    impaired = PermissibleValue(
        text="impaired",
        description="Impaired function")
    disrupted = PermissibleValue(
        text="disrupted",
        description="Disrupted process or structure")
    activated = PermissibleValue(
        text="activated",
        description="Activated process or pathway")
    inhibited = PermissibleValue(
        text="inhibited",
        description="Inhibited process or pathway")

    _defn = EnumDefinition(
        name="BiologicalActionEnum",
        description="Types of biological changes or actions in key events.",
    )

class BiologicalOrganizationLevelEnum(EnumDefinitionImpl):
    """
    Levels of biological organization for key events.
    """
    molecular = PermissibleValue(
        text="molecular",
        description="Molecular level (genes, proteins, metabolites)")
    cellular = PermissibleValue(
        text="cellular",
        description="Cellular level (cell function, signaling)")
    tissue = PermissibleValue(
        text="tissue",
        description="Tissue level (tissue structure, function)")
    organ = PermissibleValue(
        text="organ",
        description="Organ level (organ function)")
    organism = PermissibleValue(
        text="organism",
        description="Whole organism level (systemic effects)")
    population = PermissibleValue(
        text="population",
        description="Population level (ecological effects)")

    _defn = EnumDefinition(
        name="BiologicalOrganizationLevelEnum",
        description="Levels of biological organization for key events.",
    )

class EvidenceSupportEnum(EnumDefinitionImpl):
    """
    Levels of evidence support for key event relationships.
    """
    strong = PermissibleValue(
        text="strong",
        description="Strong empirical support with mechanistic understanding")
    moderate = PermissibleValue(
        text="moderate",
        description="Moderate support with some mechanistic evidence")
    weak = PermissibleValue(
        text="weak",
        description="Limited evidence or indirect support")
    not_specified = PermissibleValue(
        text="not_specified",
        description="Evidence level not specified")

    _defn = EnumDefinition(
        name="EvidenceSupportEnum",
        description="Levels of evidence support for key event relationships.",
    )

class QuantitativeUnderstandingEnum(EnumDefinitionImpl):
    """
    Levels of quantitative understanding for key event relationships.
    """
    high = PermissibleValue(
        text="high",
        description="Response-response relationship well characterized")
    moderate = PermissibleValue(
        text="moderate",
        description="Some quantitative data available")
    low = PermissibleValue(
        text="low",
        description="Limited quantitative understanding")
    not_specified = PermissibleValue(
        text="not_specified",
        description="Quantitative understanding not specified")

    _defn = EnumDefinition(
        name="QuantitativeUnderstandingEnum",
        description="Levels of quantitative understanding for key event relationships.",
    )

class OutcomeLevelEnum(EnumDefinitionImpl):
    """
    Levels at which adverse outcomes manifest.
    """
    individual = PermissibleValue(
        text="individual",
        description="Adverse outcome in an individual organism")
    population = PermissibleValue(
        text="population",
        description="Adverse outcome at the population level")

    _defn = EnumDefinition(
        name="OutcomeLevelEnum",
        description="Levels at which adverse outcomes manifest.",
    )

class CellTypeTerm(EnumDefinitionImpl):
    """
    A cell type term from the Cell Ontology (CL), under "cell".
    """
    _defn = EnumDefinition(
        name="CellTypeTerm",
        description="A cell type term from the Cell Ontology (CL), under \"cell\".",
    )

class AnatomicalEntityTerm(EnumDefinitionImpl):
    """
    An anatomical term from UBERON, under "anatomical entity".
    """
    _defn = EnumDefinition(
        name="AnatomicalEntityTerm",
        description="An anatomical term from UBERON, under \"anatomical entity\".",
    )

class ChemicalEntityTerm(EnumDefinitionImpl):
    """
    A chemical entity from CHEBI or an exposure concept from ECTO. No branch constraint because two ontologies are
    allowed — the validator still checks the term exists and the label matches.
    """
    _defn = EnumDefinition(
        name="ChemicalEntityTerm",
        description="""A chemical entity from CHEBI or an exposure concept from ECTO. No branch constraint because two ontologies are allowed — the validator still checks the term exists and the label matches.""",
    )

class SpeciesTerm(EnumDefinitionImpl):
    """
    A species from the NCBI Taxonomy. No branch constraint — the validator checks the term exists and the label
    matches.
    """
    _defn = EnumDefinition(
        name="SpeciesTerm",
        description="""A species from the NCBI Taxonomy. No branch constraint — the validator checks the term exists and the label matches.""",
    )

class UnitTerm(EnumDefinitionImpl):
    """
    A unit of measurement from UO (UCUM/QUDT/STATO ids are also allowed by the Unit class but are not label-checked).
    No branch constraint.
    """
    _defn = EnumDefinition(
        name="UnitTerm",
        description="""A unit of measurement from UO (UCUM/QUDT/STATO ids are also allowed by the Unit class but are not label-checked). No branch constraint.""",
    )

class SampleTypeEnum(EnumDefinitionImpl):
    """
    Types of biological samples for in vivo assays.
    """
    urine = PermissibleValue(
        text="urine",
        description="Urine sample")
    blood = PermissibleValue(
        text="blood",
        description="Blood sample")
    sputum = PermissibleValue(
        text="sputum",
        description="Induced or spontaneous sputum")
    balf = PermissibleValue(
        text="balf",
        description="Bronchoalveolar lavage fluid")
    nasal_epithelium = PermissibleValue(
        text="nasal_epithelium",
        description="Nasal epithelial sample")
    bronchial_epithelium = PermissibleValue(
        text="bronchial_epithelium",
        description="Bronchial epithelial sample")
    exhaled_breath_condensate = PermissibleValue(
        text="exhaled_breath_condensate",
        description="Exhaled breath condensate")
    biopsy = PermissibleValue(
        text="biopsy",
        description="Tissue biopsy")
    sweat = PermissibleValue(
        text="sweat",
        description="Sweat sample")

    _defn = EnumDefinition(
        name="SampleTypeEnum",
        description="Types of biological samples for in vivo assays.",
    )

class CellCultureGrowthModeEnum(EnumDefinitionImpl):
    """
    Cell culture growth modes.
    """
    adherent = PermissibleValue(
        text="adherent",
        description="Cells grow attached to a surface",
        meaning=CLO["0000028"])
    suspension = PermissibleValue(
        text="suspension",
        description="Cells grow suspended in culture medium",
        meaning=CLO["0000029"])
    air_liquid_interface = PermissibleValue(
        text="air_liquid_interface",
        description="Cells cultured at air-liquid interface (ALI)",
        meaning=OBI["0600047"])
    three_dimensional = PermissibleValue(
        text="three_dimensional",
        description="Cells grown in 3D matrix or scaffold")
    organoid = PermissibleValue(
        text="organoid",
        description="Self-organizing 3D tissue culture")
    spheroid = PermissibleValue(
        text="spheroid",
        description="Spherical cellular aggregates")

    _defn = EnumDefinition(
        name="CellCultureGrowthModeEnum",
        description="Cell culture growth modes.",
    )

class SubstrateTypeEnum(EnumDefinitionImpl):
    """
    Types of cell culture substrates.
    """
    plastic = PermissibleValue(
        text="plastic",
        description="Standard tissue culture-treated plastic")
    collagen_coated = PermissibleValue(
        text="collagen_coated",
        description="Collagen-coated surface")
    matrigel = PermissibleValue(
        text="matrigel",
        description="Basement membrane matrix")
    fibronectin_coated = PermissibleValue(
        text="fibronectin_coated",
        description="Fibronectin-coated surface")
    laminin_coated = PermissibleValue(
        text="laminin_coated",
        description="Laminin-coated surface")
    transwell_insert = PermissibleValue(
        text="transwell_insert",
        description="Permeable support for ALI culture")
    hydrogel = PermissibleValue(
        text="hydrogel",
        description="Three-dimensional hydrogel matrix")
    glass = PermissibleValue(
        text="glass",
        description="Glass surface or coverslip")
    pdms = PermissibleValue(
        text="pdms",
        description="Polydimethylsiloxane (microfluidics)")

    _defn = EnumDefinition(
        name="SubstrateTypeEnum",
        description="Types of cell culture substrates.",
    )

class SupplementTypeEnum(EnumDefinitionImpl):
    """
    Categories of cell culture medium supplements.
    """
    growth_factor = PermissibleValue(
        text="growth_factor",
        description="Proteins that stimulate cell growth",
        meaning=CHEBI["23924"])
    antibiotic = PermissibleValue(
        text="antibiotic",
        description="Antimicrobial substances",
        meaning=CHEBI["33281"])
    antifungal = PermissibleValue(
        text="antifungal",
        description="Antifungal agents",
        meaning=CHEBI["35718"])
    hormone = PermissibleValue(
        text="hormone",
        description="Signaling molecules",
        meaning=CHEBI["24621"])
    vitamin = PermissibleValue(
        text="vitamin",
        description="Essential vitamins",
        meaning=CHEBI["33229"])
    amino_acid = PermissibleValue(
        text="amino_acid",
        description="Amino acid supplements",
        meaning=CHEBI["33709"])
    lipid = PermissibleValue(
        text="lipid",
        description="Lipid supplements",
        meaning=CHEBI["18059"])
    trace_element = PermissibleValue(
        text="trace_element",
        description="Essential trace elements")
    attachment_factor = PermissibleValue(
        text="attachment_factor",
        description="Factors promoting cell attachment")
    differentiation_factor = PermissibleValue(
        text="differentiation_factor",
        description="Factors promoting cell differentiation")

    _defn = EnumDefinition(
        name="SupplementTypeEnum",
        description="Categories of cell culture medium supplements.",
    )

class ExperimentalGroupEnum(EnumDefinitionImpl):
    """
    The role of an experimental group in a study design, used to mark each per-condition output record.
    """
    control = PermissibleValue(
        text="control",
        description="Untreated or unexposed control group")
    vehicle_control = PermissibleValue(
        text="vehicle_control",
        description="Control group receiving the vehicle/carrier only")
    baseline = PermissibleValue(
        text="baseline",
        description="Pre-exposure or pre-treatment measurement of the same subjects")
    treated = PermissibleValue(
        text="treated",
        description="Group receiving the exposure or treatment")
    recovery = PermissibleValue(
        text="recovery",
        description="Post-exposure recovery period measurement")
    sham = PermissibleValue(
        text="sham",
        description="Sham-treated control group")

    _defn = EnumDefinition(
        name="ExperimentalGroupEnum",
        description="The role of an experimental group in a study design, used to mark each per-condition output record.",
    )

class CentralTendencyEnum(EnumDefinitionImpl):
    """
    What kind of central value a reported number represents.
    """
    mean = PermissibleValue(
        text="mean",
        description="Arithmetic mean")
    median = PermissibleValue(
        text="median",
        description="Median")
    geometric_mean = PermissibleValue(
        text="geometric_mean",
        description="Geometric mean")
    single_value = PermissibleValue(
        text="single_value",
        description="A single measurement, not an aggregate")

    _defn = EnumDefinition(
        name="CentralTendencyEnum",
        description="What kind of central value a reported number represents.",
    )

class VariabilityTypeEnum(EnumDefinitionImpl):
    """
    Kinds of variability or uncertainty reported around a value.
    """
    standard_deviation = PermissibleValue(
        text="standard_deviation",
        description="Standard deviation (SD)")
    standard_error = PermissibleValue(
        text="standard_error",
        description="Standard error of the mean (SEM)")
    confidence_interval_95 = PermissibleValue(
        text="confidence_interval_95",
        description="95% confidence interval")
    confidence_interval_other = PermissibleValue(
        text="confidence_interval_other",
        description="Confidence interval at a level other than 95%")
    range = PermissibleValue(
        text="range",
        description="Minimum-maximum range of observed values")
    interquartile_range = PermissibleValue(
        text="interquartile_range",
        description="Interquartile range (IQR)")

    _defn = EnumDefinition(
        name="VariabilityTypeEnum",
        description="Kinds of variability or uncertainty reported around a value.",
    )

class ChangeTypeEnum(EnumDefinitionImpl):
    """
    Forms in which a change relative to control can be expressed.
    """
    absolute_difference = PermissibleValue(
        text="absolute_difference",
        description="Treated minus control, in the measurement's own unit")
    percent_change = PermissibleValue(
        text="percent_change",
        description="Change as a percentage of the control value")
    fold_change = PermissibleValue(
        text="fold_change",
        description="Treated divided by control, expressed as fold")
    ratio = PermissibleValue(
        text="ratio",
        description="Ratio of treated to control")

    _defn = EnumDefinition(
        name="ChangeTypeEnum",
        description="Forms in which a change relative to control can be expressed.",
    )

class ChangeDirectionEnum(EnumDefinitionImpl):
    """
    Direction of a change in the treated group relative to control.
    """
    increased = PermissibleValue(
        text="increased",
        description="Treated value is higher than control")
    decreased = PermissibleValue(
        text="decreased",
        description="Treated value is lower than control")
    no_change = PermissibleValue(
        text="no_change",
        description="No meaningful difference from control")

    _defn = EnumDefinition(
        name="ChangeDirectionEnum",
        description="Direction of a change in the treated group relative to control.",
    )

class DerivationEnum(EnumDefinitionImpl):
    """
    Provenance of an analysis-layer value.
    """
    reported_in_paper = PermissibleValue(
        text="reported_in_paper",
        description="The value was stated directly in the publication")
    computed = PermissibleValue(
        text="computed",
        description="The value was calculated from extracted values")

    _defn = EnumDefinition(
        name="DerivationEnum",
        description="Provenance of an analysis-layer value.",
    )

class AssayContextCapabilityEnum(EnumDefinitionImpl):
    """
    Indicates what experimental contexts an assay class supports. Used to constrain valid study_subject types and
    enable context-appropriate slots.
    """
    in_vitro_only = PermissibleValue(
        text="in_vitro_only",
        description="Assay can only be performed in vitro (cell cultures, tissue slices, organoids, etc.)")
    in_vivo_only = PermissibleValue(
        text="in_vivo_only",
        description="""Assay can only be performed in vivo (requires samples from or measurements on living human or animal subjects)""")
    in_vitro_or_in_vivo = PermissibleValue(
        text="in_vitro_or_in_vivo",
        description="""Assay can be performed in either in vitro or in vivo contexts depending on the experimental design""")

    _defn = EnumDefinition(
        name="AssayContextCapabilityEnum",
        description="""Indicates what experimental contexts an assay class supports. Used to constrain valid study_subject types and enable context-appropriate slots.""",
    )

class CiliaryMotionPatternEnum(EnumDefinitionImpl):
    """
    Patterns of ciliary motion.
    """
    coordinated = PermissibleValue(
        text="coordinated",
        description="Normal coordinated beating pattern")
    dyskinetic = PermissibleValue(
        text="dyskinetic",
        description="Abnormal dyskinetic motion")
    immotile = PermissibleValue(
        text="immotile",
        description="Non-motile/static cilia")
    rotational = PermissibleValue(
        text="rotational",
        description="Rotational motion pattern")
    stiff = PermissibleValue(
        text="stiff",
        description="Stiff/rigid beating")

    _defn = EnumDefinition(
        name="CiliaryMotionPatternEnum",
        description="Patterns of ciliary motion.",
    )

class DirectionalityEnum(EnumDefinitionImpl):
    """
    Directionality of mucociliary transport.
    """
    normal = PermissibleValue(
        text="normal",
        description="Normal directed transport")
    reversed = PermissibleValue(
        text="reversed",
        description="Reversed transport direction")
    absent = PermissibleValue(
        text="absent",
        description="No directed transport")
    variable = PermissibleValue(
        text="variable",
        description="Variable/inconsistent direction")

    _defn = EnumDefinition(
        name="DirectionalityEnum",
        description="Directionality of mucociliary transport.",
    )

class ModelTypeEnum(EnumDefinitionImpl):
    """
    Working-group split between calculation workflows and value-generating programs (Bell, Dec 2026).
    """
    MATHEMATICAL_MODEL = PermissibleValue(
        text="MATHEMATICAL_MODEL",
        title="Mathematical model",
        description="""A calculation or workflow used to compute a concentration or dose (MPPD, HTTK, a reverse-dosimetry calculation).""")
    COMPUTATIONAL_MODEL = PermissibleValue(
        text="COMPUTATIONAL_MODEL",
        title="Computational model",
        description="A program that generates a parameter value (OPERA, EPI Suite, a QSAR tool).")
    OTHER = PermissibleValue(
        text="OTHER",
        title="Other",
        description="A model type not fitting the two categories above.")

    _defn = EnumDefinition(
        name="ModelTypeEnum",
        description="Working-group split between calculation workflows and value-generating programs (Bell, Dec 2026).",
    )

class ValueProvenanceEnum(EnumDefinitionImpl):
    """
    Where a value came from. Mirrors the Information Origin rows of the working group's schema-inputs workbook. Never
    infer the negative: an unmentioned value that the model must have filled in is MODEL_DEFAULT (or INFERRED when
    reconstructed), not ASSUMED.
    """
    REPORTED = PermissibleValue(
        text="REPORTED",
        title="Reported",
        description="Stated in the source document.")
    DIRECTLY_MEASURED = PermissibleValue(
        text="DIRECTLY_MEASURED",
        title="Directly measured",
        description="Measured in the study (e.g., plethysmography ventilation values), with the method stated.")
    CALCULATED = PermissibleValue(
        text="CALCULATED",
        title="Calculated / derived",
        description="Computed from other reported values.")
    ASSUMED = PermissibleValue(
        text="ASSUMED",
        title="Assumed",
        description="Explicitly assumed by the source or the modeler.")
    MODEL_DEFAULT = PermissibleValue(
        text="MODEL_DEFAULT",
        title="Model default",
        description="The model's built-in value, used because none was supplied.")
    INFERRED = PermissibleValue(
        text="INFERRED",
        title="Inferred",
        description="""Reconstructed from context (e.g., species implies an airway morphometry; \"rainbow trout\" implies a species).""")
    CONSTANT = PermissibleValue(
        text="CONSTANT",
        title="Constant",
        description="A physical constant not expected to be surfaced in sources.")
    REFERENCE_VALUE = PermissibleValue(
        text="REFERENCE_VALUE",
        title="Reference / literature value",
        description="""Taken from a reference compilation (e.g., ICRP reference person ventilation values), with the compilation named in provenance_source.""")

    _defn = EnumDefinition(
        name="ValueProvenanceEnum",
        description="""Where a value came from. Mirrors the Information Origin rows of the working group's schema-inputs workbook. Never infer the negative: an unmentioned value that the model must have filled in is MODEL_DEFAULT (or INFERRED when reconstructed), not ASSUMED.""",
    )

class DoseQuantityEnum(EnumDefinitionImpl):
    """
    Which named dose quantity a value represents - carried from the working group's term table.
    """
    INHALED_DOSE = PermissibleValue(
        text="INHALED_DOSE",
        title="Inhaled dose",
        description="Amount entering the respiratory tract.")
    DEPOSITED_DOSE = PermissibleValue(
        text="DEPOSITED_DOSE",
        title="Deposited dose",
        description="Amount depositing in a region of the respiratory tract.")
    RETAINED_DOSE = PermissibleValue(
        text="RETAINED_DOSE",
        title="Retained dose",
        description="Amount remaining after clearance over a stated time.")
    DELIVERED_DOSE = PermissibleValue(
        text="DELIVERED_DOSE",
        title="Delivered dose",
        description="Amount reaching the biologically relevant target site (or, in vitro, the cell surface).")

    _defn = EnumDefinition(
        name="DoseQuantityEnum",
        description="Which named dose quantity a value represents - carried from the working group's term table.",
    )

class ConcentrationMetricEnum(EnumDefinitionImpl):
    """
    The basis of a reported aerosol concentration (GD 39 section 6.2).
    """
    MASS = PermissibleValue(
        text="MASS",
        title="Mass basis",
        description="e.g. ug/m3")
    NUMBER = PermissibleValue(
        text="NUMBER",
        title="Number basis",
        description="e.g. particles/cm3")
    SURFACE_AREA = PermissibleValue(
        text="SURFACE_AREA",
        title="Surface-area basis",
        description="e.g. um2/cm3")

    _defn = EnumDefinition(
        name="ConcentrationMetricEnum",
        description="The basis of a reported aerosol concentration (GD 39 section 6.2).",
    )

class ConcentrationMeasurementMethodEnum(EnumDefinitionImpl):
    """
    How the reported exposure concentration was determined.
    """
    NOMINAL = PermissibleValue(
        text="NOMINAL",
        title="Nominal",
        description="Mass of material fed in divided by airflow; not measured.")
    ANALYTICAL_GRAVIMETRIC = PermissibleValue(
        text="ANALYTICAL_GRAVIMETRIC",
        title="Analytical - gravimetric",
        description="Filter weighing per sample (TG 412 standard practice).")
    ANALYTICAL_OTHER = PermissibleValue(
        text="ANALYTICAL_OTHER",
        title="Analytical - other",
        description="Other direct measurement (photometric, chemical analysis), named in evidence or description.")

    _defn = EnumDefinition(
        name="ConcentrationMeasurementMethodEnum",
        description="How the reported exposure concentration was determined.",
    )

class ExposureConfigurationEnum(EnumDefinitionImpl):
    """
    How the subject met the test atmosphere.
    """
    WHOLE_BODY = PermissibleValue(
        text="WHOLE_BODY",
        title="Whole-body")
    NOSE_ONLY = PermissibleValue(
        text="NOSE_ONLY",
        title="Nose-only")
    HEAD_ONLY = PermissibleValue(
        text="HEAD_ONLY",
        title="Head-only")
    OTHER = PermissibleValue(
        text="OTHER",
        title="Other",
        description="e.g. intratracheal instillation, in vitro air-liquid interface delivery.")

    _defn = EnumDefinition(
        name="ExposureConfigurationEnum",
        description="How the subject met the test atmosphere.",
    )

# Slots
class slots:
    pass

slots.adverse_outcome_pathways = Slot(uri=SOMA.adverse_outcome_pathways, name="adverse_outcome_pathways", curie=SOMA.curie('adverse_outcome_pathways'),
                   model_uri=SOMA.adverse_outcome_pathways, domain=None, range=Optional[Union[dict[Union[str, AdverseOutcomePathwayId], Union[dict, AdverseOutcomePathway]], list[Union[dict, AdverseOutcomePathway]]]])

slots.response_comparisons = Slot(uri=SOMA.response_comparisons, name="response_comparisons", curie=SOMA.curie('response_comparisons'),
                   model_uri=SOMA.response_comparisons, domain=None, range=Optional[Union[dict[Union[str, ResponseComparisonId], Union[dict, ResponseComparison]], list[Union[dict, ResponseComparison]]]])

slots.ciliary_function_assays = Slot(uri=SOMA.ciliary_function_assays, name="ciliary_function_assays", curie=SOMA.curie('ciliary_function_assays'),
                   model_uri=SOMA.ciliary_function_assays, domain=None, range=Optional[Union[dict[Union[str, CiliaryFunctionAssayId], Union[dict, CiliaryFunctionAssay]], list[Union[dict, CiliaryFunctionAssay]]]])

slots.asl_assays = Slot(uri=SOMA.asl_assays, name="asl_assays", curie=SOMA.curie('asl_assays'),
                   model_uri=SOMA.asl_assays, domain=None, range=Optional[Union[dict[Union[str, ASLAssayId], Union[dict, ASLAssay]], list[Union[dict, ASLAssay]]]])

slots.mcc_assays = Slot(uri=SOMA.mcc_assays, name="mcc_assays", curie=SOMA.curie('mcc_assays'),
                   model_uri=SOMA.mcc_assays, domain=None, range=Optional[Union[dict[Union[str, MucociliaryClearanceAssayId], Union[dict, MucociliaryClearanceAssay]], list[Union[dict, MucociliaryClearanceAssay]]]])

slots.oxidative_stress_assays = Slot(uri=SOMA.oxidative_stress_assays, name="oxidative_stress_assays", curie=SOMA.curie('oxidative_stress_assays'),
                   model_uri=SOMA.oxidative_stress_assays, domain=None, range=Optional[Union[dict[Union[str, OxidativeStressAssayId], Union[dict, OxidativeStressAssay]], list[Union[dict, OxidativeStressAssay]]]])

slots.cftr_assays = Slot(uri=SOMA.cftr_assays, name="cftr_assays", curie=SOMA.curie('cftr_assays'),
                   model_uri=SOMA.cftr_assays, domain=None, range=Optional[Union[dict[Union[str, CFTRFunctionAssayId], Union[dict, CFTRFunctionAssay]], list[Union[dict, CFTRFunctionAssay]]]])

slots.egfr_signaling_assays = Slot(uri=SOMA.egfr_signaling_assays, name="egfr_signaling_assays", curie=SOMA.curie('egfr_signaling_assays'),
                   model_uri=SOMA.egfr_signaling_assays, domain=None, range=Optional[Union[dict[Union[str, EGFRSignalingAssayId], Union[dict, EGFRSignalingAssay]], list[Union[dict, EGFRSignalingAssay]]]])

slots.goblet_cell_assays = Slot(uri=SOMA.goblet_cell_assays, name="goblet_cell_assays", curie=SOMA.curie('goblet_cell_assays'),
                   model_uri=SOMA.goblet_cell_assays, domain=None, range=Optional[Union[dict[Union[str, GobletCellAssayId], Union[dict, GobletCellAssay]], list[Union[dict, GobletCellAssay]]]])

slots.balf_sputum_assays = Slot(uri=SOMA.balf_sputum_assays, name="balf_sputum_assays", curie=SOMA.curie('balf_sputum_assays'),
                   model_uri=SOMA.balf_sputum_assays, domain=None, range=Optional[Union[dict[Union[str, BALFSputumAssayId], Union[dict, BALFSputumAssay]], list[Union[dict, BALFSputumAssay]]]])

slots.lung_function_assays = Slot(uri=SOMA.lung_function_assays, name="lung_function_assays", curie=SOMA.curie('lung_function_assays'),
                   model_uri=SOMA.lung_function_assays, domain=None, range=Optional[Union[dict[Union[str, LungFunctionAssayId], Union[dict, LungFunctionAssay]], list[Union[dict, LungFunctionAssay]]]])

slots.foxj_assays = Slot(uri=SOMA.foxj_assays, name="foxj_assays", curie=SOMA.curie('foxj_assays'),
                   model_uri=SOMA.foxj_assays, domain=None, range=Optional[Union[dict[Union[str, FoxJExpressionAssayId], Union[dict, FoxJExpressionAssay]], list[Union[dict, FoxJExpressionAssay]]]])

slots.gene_expression_assays = Slot(uri=SOMA.gene_expression_assays, name="gene_expression_assays", curie=SOMA.curie('gene_expression_assays'),
                   model_uri=SOMA.gene_expression_assays, domain=None, range=Optional[Union[dict[Union[str, GeneExpressionAssayId], Union[dict, GeneExpressionAssay]], list[Union[dict, GeneExpressionAssay]]]])

slots.protocols = Slot(uri=SOMA.protocols, name="protocols", curie=SOMA.curie('protocols'),
                   model_uri=SOMA.protocols, domain=None, range=Optional[Union[dict[Union[str, ProtocolId], Union[dict, Protocol]], list[Union[dict, Protocol]]]])

slots.reference = Slot(uri=EVIDENCE.reference, name="reference", curie=EVIDENCE.curie('reference'),
                   model_uri=SOMA.reference, domain=None, range=Optional[str],
                   pattern=re.compile(r'^PMID:\d+$'))

slots.reference_title = Slot(uri=EVIDENCE.reference_title, name="reference_title", curie=EVIDENCE.curie('reference_title'),
                   model_uri=SOMA.reference_title, domain=None, range=Optional[str])

slots.supports = Slot(uri=EVIDENCE.supports, name="supports", curie=EVIDENCE.curie('supports'),
                   model_uri=SOMA.supports, domain=None, range=Optional[Union[str, "EvidenceItemSupportEnum"]])

slots.evidence_source = Slot(uri=EVIDENCE.evidence_source, name="evidence_source", curie=EVIDENCE.curie('evidence_source'),
                   model_uri=SOMA.evidence_source, domain=None, range=Optional[Union[str, "EvidenceSourceEnum"]])

slots.snippet = Slot(uri=EVIDENCE.snippet, name="snippet", curie=EVIDENCE.curie('snippet'),
                   model_uri=SOMA.snippet, domain=None, range=Optional[str])

slots.explanation = Slot(uri=EVIDENCE.explanation, name="explanation", curie=EVIDENCE.curie('explanation'),
                   model_uri=SOMA.explanation, domain=None, range=Optional[str])

slots.article_section = Slot(uri=EVIDENCE.article_section, name="article_section", curie=EVIDENCE.curie('article_section'),
                   model_uri=SOMA.article_section, domain=None, range=Optional[Union[str, "ArticleSectionEnum"]])

slots.figure_reference = Slot(uri=EVIDENCE.figure_reference, name="figure_reference", curie=EVIDENCE.curie('figure_reference'),
                   model_uri=SOMA.figure_reference, domain=None, range=Optional[str])

slots.doi = Slot(uri=EVIDENCE.doi, name="doi", curie=EVIDENCE.curie('doi'),
                   model_uri=SOMA.doi, domain=None, range=Optional[str])

slots.evidence = Slot(uri=EVIDENCE.evidence, name="evidence", curie=EVIDENCE.curie('evidence'),
                   model_uri=SOMA.evidence, domain=None, range=Optional[Union[Union[dict, EvidenceItem], list[Union[dict, EvidenceItem]]]])

slots.source_publication = Slot(uri=EVIDENCE.source_publication, name="source_publication", curie=EVIDENCE.curie('source_publication'),
                   model_uri=SOMA.source_publication, domain=None, range=Optional[Union[dict, PublicationReference]])

slots.id = Slot(uri=AOP_FRAMEWORK.id, name="id", curie=AOP_FRAMEWORK.curie('id'),
                   model_uri=SOMA.id, domain=None, range=URIRef)

slots.name = Slot(uri=SCHEMA.name, name="name", curie=SCHEMA.curie('name'),
                   model_uri=SOMA.name, domain=None, range=Optional[str])

slots.description = Slot(uri=SCHEMA.description, name="description", curie=SCHEMA.curie('description'),
                   model_uri=SOMA.description, domain=None, range=Optional[str])

slots.biological_process = Slot(uri=AOP_FRAMEWORK.biological_process, name="biological_process", curie=AOP_FRAMEWORK.curie('biological_process'),
                   model_uri=SOMA.biological_process, domain=None, range=Optional[Union[str, URIorCURIE]],
                   pattern=re.compile(r'^GO:\d{7}$'))

slots.biological_object = Slot(uri=AOP_FRAMEWORK.biological_object, name="biological_object", curie=AOP_FRAMEWORK.curie('biological_object'),
                   model_uri=SOMA.biological_object, domain=None, range=Optional[str])

slots.biological_action = Slot(uri=AOP_FRAMEWORK.biological_action, name="biological_action", curie=AOP_FRAMEWORK.curie('biological_action'),
                   model_uri=SOMA.biological_action, domain=None, range=Optional[Union[str, "BiologicalActionEnum"]])

slots.level_of_biological_organization = Slot(uri=AOP_FRAMEWORK.level_of_biological_organization, name="level_of_biological_organization", curie=AOP_FRAMEWORK.curie('level_of_biological_organization'),
                   model_uri=SOMA.level_of_biological_organization, domain=None, range=Optional[Union[str, "BiologicalOrganizationLevelEnum"]])

slots.occurs_in_cell_type = Slot(uri=AOP_FRAMEWORK.occurs_in_cell_type, name="occurs_in_cell_type", curie=AOP_FRAMEWORK.curie('occurs_in_cell_type'),
                   model_uri=SOMA.occurs_in_cell_type, domain=None, range=Optional[Union[str, URIorCURIE]],
                   pattern=re.compile(r'^CL:\d{7}$'))

slots.occurs_in_anatomy = Slot(uri=AOP_FRAMEWORK.occurs_in_anatomy, name="occurs_in_anatomy", curie=AOP_FRAMEWORK.curie('occurs_in_anatomy'),
                   model_uri=SOMA.occurs_in_anatomy, domain=None, range=Optional[Union[str, URIorCURIE]],
                   pattern=re.compile(r'^UBERON:\d{7}$'))

slots.aopwiki_id = Slot(uri=AOP_FRAMEWORK.aopwiki_id, name="aopwiki_id", curie=AOP_FRAMEWORK.curie('aopwiki_id'),
                   model_uri=SOMA.aopwiki_id, domain=None, range=Optional[str])

slots.upstream_key_events = Slot(uri=AOP_FRAMEWORK.upstream_key_events, name="upstream_key_events", curie=AOP_FRAMEWORK.curie('upstream_key_events'),
                   model_uri=SOMA.upstream_key_events, domain=None, range=Optional[Union[dict[Union[str, KeyEventId], Union[dict, KeyEvent]], list[Union[dict, KeyEvent]]]])

slots.downstream_key_events = Slot(uri=AOP_FRAMEWORK.downstream_key_events, name="downstream_key_events", curie=AOP_FRAMEWORK.curie('downstream_key_events'),
                   model_uri=SOMA.downstream_key_events, domain=None, range=Optional[Union[dict[Union[str, KeyEventId], Union[dict, KeyEvent]], list[Union[dict, KeyEvent]]]])

slots.upstream_event = Slot(uri=AOP_FRAMEWORK.upstream_event, name="upstream_event", curie=AOP_FRAMEWORK.curie('upstream_event'),
                   model_uri=SOMA.upstream_event, domain=None, range=Optional[Union[dict, KeyEvent]])

slots.downstream_event = Slot(uri=AOP_FRAMEWORK.downstream_event, name="downstream_event", curie=AOP_FRAMEWORK.curie('downstream_event'),
                   model_uri=SOMA.downstream_event, domain=None, range=Optional[Union[dict, KeyEvent]])

slots.relationship_type = Slot(uri=AOP_FRAMEWORK.relationship_type, name="relationship_type", curie=AOP_FRAMEWORK.curie('relationship_type'),
                   model_uri=SOMA.relationship_type, domain=None, range=Optional[str])

slots.evidence_support = Slot(uri=AOP_FRAMEWORK.evidence_support, name="evidence_support", curie=AOP_FRAMEWORK.curie('evidence_support'),
                   model_uri=SOMA.evidence_support, domain=None, range=Optional[Union[str, "EvidenceSupportEnum"]])

slots.quantitative_understanding = Slot(uri=AOP_FRAMEWORK.quantitative_understanding, name="quantitative_understanding", curie=AOP_FRAMEWORK.curie('quantitative_understanding'),
                   model_uri=SOMA.quantitative_understanding, domain=None, range=Optional[Union[str, "QuantitativeUnderstandingEnum"]])

slots.outcome_level = Slot(uri=AOP_FRAMEWORK.outcome_level, name="outcome_level", curie=AOP_FRAMEWORK.curie('outcome_level'),
                   model_uri=SOMA.outcome_level, domain=None, range=Optional[Union[str, "OutcomeLevelEnum"]])

slots.outcome_term = Slot(uri=AOP_FRAMEWORK.outcome_term, name="outcome_term", curie=AOP_FRAMEWORK.curie('outcome_term'),
                   model_uri=SOMA.outcome_term, domain=None, range=Optional[Union[str, URIorCURIE]],
                   pattern=re.compile(r'^(MONDO:\d{7}|HP:\d{7})$'))

slots.adverse_outcomes = Slot(uri=AOP_FRAMEWORK.adverse_outcomes, name="adverse_outcomes", curie=AOP_FRAMEWORK.curie('adverse_outcomes'),
                   model_uri=SOMA.adverse_outcomes, domain=None, range=Optional[Union[dict[Union[str, AdverseOutcomeId], Union[dict, AdverseOutcome]], list[Union[dict, AdverseOutcome]]]])

slots.molecular_initiating_event = Slot(uri=AOP_FRAMEWORK.molecular_initiating_event, name="molecular_initiating_event", curie=AOP_FRAMEWORK.curie('molecular_initiating_event'),
                   model_uri=SOMA.molecular_initiating_event, domain=None, range=Optional[Union[dict, MolecularInitiatingEvent]])

slots.key_events = Slot(uri=AOP_FRAMEWORK.key_events, name="key_events", curie=AOP_FRAMEWORK.curie('key_events'),
                   model_uri=SOMA.key_events, domain=None, range=Optional[Union[dict[Union[str, KeyEventId], Union[dict, KeyEvent]], list[Union[dict, KeyEvent]]]])

slots.key_event_relationships = Slot(uri=AOP_FRAMEWORK.key_event_relationships, name="key_event_relationships", curie=AOP_FRAMEWORK.curie('key_event_relationships'),
                   model_uri=SOMA.key_event_relationships, domain=None, range=Optional[Union[dict[Union[str, KeyEventRelationshipId], Union[dict, KeyEventRelationship]], list[Union[dict, KeyEventRelationship]]]])

slots.adverse_outcome = Slot(uri=AOP_FRAMEWORK.adverse_outcome, name="adverse_outcome", curie=AOP_FRAMEWORK.curie('adverse_outcome'),
                   model_uri=SOMA.adverse_outcome, domain=None, range=Optional[Union[dict, AdverseOutcome]])

slots.stressors = Slot(uri=AOP_FRAMEWORK.stressors, name="stressors", curie=AOP_FRAMEWORK.curie('stressors'),
                   model_uri=SOMA.stressors, domain=None, range=Optional[Union[str, list[str]]])

slots.target_molecule = Slot(uri=AOP_FRAMEWORK.target_molecule, name="target_molecule", curie=AOP_FRAMEWORK.curie('target_molecule'),
                   model_uri=SOMA.target_molecule, domain=None, range=Optional[str])

slots.informs_on_key_event = Slot(uri=ASSAY_BASE.informs_on_key_event, name="informs_on_key_event", curie=ASSAY_BASE.curie('informs_on_key_event'),
                   model_uri=SOMA.informs_on_key_event, domain=None, range=Optional[Union[dict, KeyEvent]])

slots.has_specified_output = Slot(uri=ASSAY_BASE.has_specified_output, name="has_specified_output", curie=ASSAY_BASE.curie('has_specified_output'),
                   model_uri=SOMA.has_specified_output, domain=None, range=Optional[Union[dict[Union[str, AssayOutputMeasurementId], Union[dict, AssayOutputMeasurement]], list[Union[dict, AssayOutputMeasurement]]]])

slots.experimental_group = Slot(uri=ASSAY_BASE.experimental_group, name="experimental_group", curie=ASSAY_BASE.curie('experimental_group'),
                   model_uri=SOMA.experimental_group, domain=None, range=Optional[Union[str, "ExperimentalGroupEnum"]])

slots.measured_under = Slot(uri=ASSAY_BASE.measured_under, name="measured_under", curie=ASSAY_BASE.curie('measured_under'),
                   model_uri=SOMA.measured_under, domain=None, range=Optional[Union[str, ExposureConditionId]])

slots.data_in_figure_only = Slot(uri=ASSAY_BASE.data_in_figure_only, name="data_in_figure_only", curie=ASSAY_BASE.curie('data_in_figure_only'),
                   model_uri=SOMA.data_in_figure_only, domain=None, range=Optional[Union[bool, Bool]])

slots.cell_type = Slot(uri=EFO['0000324'], name="cell_type", curie=EFO.curie('0000324'),
                   model_uri=SOMA.cell_type, domain=None, range=Optional[Union[dict, CellTypeReference]])

slots.target_cell_type = Slot(uri=ASSAY_BASE.target_cell_type, name="target_cell_type", curie=ASSAY_BASE.curie('target_cell_type'),
                   model_uri=SOMA.target_cell_type, domain=None, range=Optional[Union[dict, CellTypeReference]])

slots.species = Slot(uri=ASSAY_BASE.species, name="species", curie=ASSAY_BASE.curie('species'),
                   model_uri=SOMA.species, domain=None, range=Optional[Union[dict, SpeciesReference]])

slots.subject_type = Slot(uri=ASSAY_BASE.subject_type, name="subject_type", curie=ASSAY_BASE.curie('subject_type'),
                   model_uri=SOMA.subject_type, domain=None, range=Optional[str])

slots.study_subject = Slot(uri=ASSAY_BASE.study_subject, name="study_subject", curie=ASSAY_BASE.curie('study_subject'),
                   model_uri=SOMA.study_subject, domain=None, range=Optional[Union[dict, StudySubject]])

slots.sample_collection_method = Slot(uri=ASSAY_BASE.sample_collection_method, name="sample_collection_method", curie=ASSAY_BASE.curie('sample_collection_method'),
                   model_uri=SOMA.sample_collection_method, domain=None, range=Optional[str])

slots.clinical_context = Slot(uri=ASSAY_BASE.clinical_context, name="clinical_context", curie=ASSAY_BASE.curie('clinical_context'),
                   model_uri=SOMA.clinical_context, domain=None, range=Optional[str])

slots.has_exposure_condition = Slot(uri=ASSAY_BASE.has_exposure_condition, name="has_exposure_condition", curie=ASSAY_BASE.curie('has_exposure_condition'),
                   model_uri=SOMA.has_exposure_condition, domain=None, range=Optional[Union[dict[Union[str, ExposureConditionId], Union[dict, ExposureCondition]], list[Union[dict, ExposureCondition]]]])

slots.protocol_type = Slot(uri=ASSAY_BASE.protocol_type, name="protocol_type", curie=ASSAY_BASE.curie('protocol_type'),
                   model_uri=SOMA.protocol_type, domain=None, range=Optional[str])

slots.follows_protocols = Slot(uri=ASSAY_BASE.follows_protocols, name="follows_protocols", curie=ASSAY_BASE.curie('follows_protocols'),
                   model_uri=SOMA.follows_protocols, domain=None, range=Optional[Union[dict[Union[str, ProtocolId], Union[dict, Protocol]], list[Union[dict, Protocol]]]])

slots.sub_protocols = Slot(uri=ASSAY_BASE.sub_protocols, name="sub_protocols", curie=ASSAY_BASE.curie('sub_protocols'),
                   model_uri=SOMA.sub_protocols, domain=None, range=Optional[Union[dict[Union[str, ProtocolId], Union[dict, Protocol]], list[Union[dict, Protocol]]]])

slots.days_at_differentiation = Slot(uri=ASSAY_BASE.days_at_differentiation, name="days_at_differentiation", curie=ASSAY_BASE.curie('days_at_differentiation'),
                   model_uri=SOMA.days_at_differentiation, domain=None, range=Optional[int])

slots.donor_info = Slot(uri=ASSAY_BASE.donor_info, name="donor_info", curie=ASSAY_BASE.curie('donor_info'),
                   model_uri=SOMA.donor_info, domain=None, range=Optional[str])

slots.replicates_per_donor = Slot(uri=ASSAY_BASE.replicates_per_donor, name="replicates_per_donor", curie=ASSAY_BASE.curie('replicates_per_donor'),
                   model_uri=SOMA.replicates_per_donor, domain=None, range=Optional[int])

slots.assay_date = Slot(uri=ASSAY_BASE.assay_date, name="assay_date", curie=ASSAY_BASE.curie('assay_date'),
                   model_uri=SOMA.assay_date, domain=None, range=Optional[Union[str, XSDDate]])

slots.age = Slot(uri=ASSAY_BASE.age, name="age", curie=ASSAY_BASE.curie('age'),
                   model_uri=SOMA.age, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.sex = Slot(uri=ASSAY_BASE.sex, name="sex", curie=ASSAY_BASE.curie('sex'),
                   model_uri=SOMA.sex, domain=None, range=Optional[str])

slots.subject_characteristics = Slot(uri=ASSAY_BASE.subject_characteristics, name="subject_characteristics", curie=ASSAY_BASE.curie('subject_characteristics'),
                   model_uri=SOMA.subject_characteristics, domain=None, range=Optional[str])

slots.sample_type = Slot(uri=ASSAY_BASE.sample_type, name="sample_type", curie=ASSAY_BASE.curie('sample_type'),
                   model_uri=SOMA.sample_type, domain=None, range=Optional[Union[str, "SampleTypeEnum"]])

slots.collection_site = Slot(uri=ASSAY_BASE.collection_site, name="collection_site", curie=ASSAY_BASE.curie('collection_site'),
                   model_uri=SOMA.collection_site, domain=None, range=Optional[str])

slots.collection_date = Slot(uri=ASSAY_BASE.collection_date, name="collection_date", curie=ASSAY_BASE.curie('collection_date'),
                   model_uri=SOMA.collection_date, domain=None, range=Optional[Union[str, XSDDate]])

slots.cohort_size = Slot(uri=ASSAY_BASE.cohort_size, name="cohort_size", curie=ASSAY_BASE.curie('cohort_size'),
                   model_uri=SOMA.cohort_size, domain=None, range=Optional[int])

slots.inclusion_criteria = Slot(uri=ASSAY_BASE.inclusion_criteria, name="inclusion_criteria", curie=ASSAY_BASE.curie('inclusion_criteria'),
                   model_uri=SOMA.inclusion_criteria, domain=None, range=Optional[str])

slots.age_range = Slot(uri=ASSAY_BASE.age_range, name="age_range", curie=ASSAY_BASE.curie('age_range'),
                   model_uri=SOMA.age_range, domain=None, range=Optional[Union[dict, QuantityRange]])

slots.subjects = Slot(uri=ASSAY_BASE.subjects, name="subjects", curie=ASSAY_BASE.curie('subjects'),
                   model_uri=SOMA.subjects, domain=None, range=Optional[Union[dict[Union[str, InVivoSubjectId], Union[dict, InVivoSubject]], list[Union[dict, InVivoSubject]]]])

slots.member_of_cohort = Slot(uri=ASSAY_BASE.member_of_cohort, name="member_of_cohort", curie=ASSAY_BASE.curie('member_of_cohort'),
                   model_uri=SOMA.member_of_cohort, domain=None, range=Optional[Union[str, PopulationSubjectId]])

slots.protocol_version = Slot(uri=ASSAY_BASE.protocol_version, name="protocol_version", curie=ASSAY_BASE.curie('protocol_version'),
                   model_uri=SOMA.protocol_version, domain=None, range=Optional[str])

slots.sop_reference = Slot(uri=ASSAY_BASE.sop_reference, name="sop_reference", curie=ASSAY_BASE.curie('sop_reference'),
                   model_uri=SOMA.sop_reference, domain=None, range=Optional[str])

slots.imaging_frame_rate = Slot(uri=ASSAY_BASE.imaging_frame_rate, name="imaging_frame_rate", curie=ASSAY_BASE.curie('imaging_frame_rate'),
                   model_uri=SOMA.imaging_frame_rate, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.imaging_duration = Slot(uri=ASSAY_BASE.imaging_duration, name="imaging_duration", curie=ASSAY_BASE.curie('imaging_duration'),
                   model_uri=SOMA.imaging_duration, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.spatial_resolution = Slot(uri=ASSAY_BASE.spatial_resolution, name="spatial_resolution", curie=ASSAY_BASE.curie('spatial_resolution'),
                   model_uri=SOMA.spatial_resolution, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.temperature_control = Slot(uri=ASSAY_BASE.temperature_control, name="temperature_control", curie=ASSAY_BASE.curie('temperature_control'),
                   model_uri=SOMA.temperature_control, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.humidity_control = Slot(uri=ASSAY_BASE.humidity_control, name="humidity_control", curie=ASSAY_BASE.curie('humidity_control'),
                   model_uri=SOMA.humidity_control, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.evaporation_prevention = Slot(uri=ASSAY_BASE.evaporation_prevention, name="evaporation_prevention", curie=ASSAY_BASE.curie('evaporation_prevention'),
                   model_uri=SOMA.evaporation_prevention, domain=None, range=Optional[str])

slots.fluorescent_labeling = Slot(uri=ASSAY_BASE.fluorescent_labeling, name="fluorescent_labeling", curie=ASSAY_BASE.curie('fluorescent_labeling'),
                   model_uri=SOMA.fluorescent_labeling, domain=None, range=Optional[str])

slots.fluorescent_tracer = Slot(uri=ASSAY_BASE.fluorescent_tracer, name="fluorescent_tracer", curie=ASSAY_BASE.curie('fluorescent_tracer'),
                   model_uri=SOMA.fluorescent_tracer, domain=None, range=Optional[str])

slots.particle_tracking_method = Slot(uri=ASSAY_BASE.particle_tracking_method, name="particle_tracking_method", curie=ASSAY_BASE.curie('particle_tracking_method'),
                   model_uri=SOMA.particle_tracking_method, domain=None, range=Optional[str])

slots.particle_size = Slot(uri=ASSAY_BASE.particle_size, name="particle_size", curie=ASSAY_BASE.curie('particle_size'),
                   model_uri=SOMA.particle_size, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.spirometry_standard = Slot(uri=ASSAY_BASE.spirometry_standard, name="spirometry_standard", curie=ASSAY_BASE.curie('spirometry_standard'),
                   model_uri=SOMA.spirometry_standard, domain=None, range=Optional[str])

slots.bronchodilator_agent = Slot(uri=ASSAY_BASE.bronchodilator_agent, name="bronchodilator_agent", curie=ASSAY_BASE.curie('bronchodilator_agent'),
                   model_uri=SOMA.bronchodilator_agent, domain=None, range=Optional[str])

slots.bronchodilator_dose = Slot(uri=ASSAY_BASE.bronchodilator_dose, name="bronchodilator_dose", curie=ASSAY_BASE.curie('bronchodilator_dose'),
                   model_uri=SOMA.bronchodilator_dose, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.plethysmography_method = Slot(uri=ASSAY_BASE.plethysmography_method, name="plethysmography_method", curie=ASSAY_BASE.curie('plethysmography_method'),
                   model_uri=SOMA.plethysmography_method, domain=None, range=Optional[str])

slots.detection_method = Slot(uri=ASSAY_BASE.detection_method, name="detection_method", curie=ASSAY_BASE.curie('detection_method'),
                   model_uri=SOMA.detection_method, domain=None, range=Optional[str])

slots.staining_type = Slot(uri=ASSAY_BASE.staining_type, name="staining_type", curie=ASSAY_BASE.curie('staining_type'),
                   model_uri=SOMA.staining_type, domain=None, range=Optional[str])

slots.antibodies_used = Slot(uri=ASSAY_BASE.antibodies_used, name="antibodies_used", curie=ASSAY_BASE.curie('antibodies_used'),
                   model_uri=SOMA.antibodies_used, domain=None, range=Optional[Union[str, list[str]]])

slots.normalization_method = Slot(uri=ASSAY_BASE.normalization_method, name="normalization_method", curie=ASSAY_BASE.curie('normalization_method'),
                   model_uri=SOMA.normalization_method, domain=None, range=Optional[str])

slots.quality_control_criteria = Slot(uri=ASSAY_BASE.quality_control_criteria, name="quality_control_criteria", curie=ASSAY_BASE.curie('quality_control_criteria'),
                   model_uri=SOMA.quality_control_criteria, domain=None, range=Optional[str])

slots.replicate_requirements = Slot(uri=ASSAY_BASE.replicate_requirements, name="replicate_requirements", curie=ASSAY_BASE.curie('replicate_requirements'),
                   model_uri=SOMA.replicate_requirements, domain=None, range=Optional[int])

slots.protocol_author = Slot(uri=ASSAY_BASE.protocol_author, name="protocol_author", curie=ASSAY_BASE.curie('protocol_author'),
                   model_uri=SOMA.protocol_author, domain=None, range=Optional[str])

slots.institution = Slot(uri=ASSAY_BASE.institution, name="institution", curie=ASSAY_BASE.curie('institution'),
                   model_uri=SOMA.institution, domain=None, range=Optional[str])

slots.publication_reference = Slot(uri=ASSAY_BASE.publication_reference, name="publication_reference", curie=ASSAY_BASE.curie('publication_reference'),
                   model_uri=SOMA.publication_reference, domain=None, range=Optional[str])

slots.last_updated = Slot(uri=ASSAY_BASE.last_updated, name="last_updated", curie=ASSAY_BASE.curie('last_updated'),
                   model_uri=SOMA.last_updated, domain=None, range=Optional[Union[str, XSDDate]])

slots.validation_status = Slot(uri=ASSAY_BASE.validation_status, name="validation_status", curie=ASSAY_BASE.curie('validation_status'),
                   model_uri=SOMA.validation_status, domain=None, range=Optional[str])

slots.fixation_method = Slot(uri=ASSAY_BASE.fixation_method, name="fixation_method", curie=ASSAY_BASE.curie('fixation_method'),
                   model_uri=SOMA.fixation_method, domain=None, range=Optional[str])

slots.counterstain = Slot(uri=ASSAY_BASE.counterstain, name="counterstain", curie=ASSAY_BASE.curie('counterstain'),
                   model_uri=SOMA.counterstain, domain=None, range=Optional[str])

slots.primer_sequences = Slot(uri=ASSAY_BASE.primer_sequences, name="primer_sequences", curie=ASSAY_BASE.curie('primer_sequences'),
                   model_uri=SOMA.primer_sequences, domain=None, range=Optional[Union[str, list[str]]])

slots.reference_gene = Slot(uri=ASSAY_BASE.reference_gene, name="reference_gene", curie=ASSAY_BASE.curie('reference_gene'),
                   model_uri=SOMA.reference_gene, domain=None, range=Optional[str])

slots.lysis_buffer = Slot(uri=ASSAY_BASE.lysis_buffer, name="lysis_buffer", curie=ASSAY_BASE.curie('lysis_buffer'),
                   model_uri=SOMA.lysis_buffer, domain=None, range=Optional[str])

slots.platform = Slot(uri=ASSAY_BASE.platform, name="platform", curie=ASSAY_BASE.curie('platform'),
                   model_uri=SOMA.platform, domain=None, range=Optional[str])

slots.equipment_required = Slot(uri=ASSAY_BASE.equipment_required, name="equipment_required", curie=ASSAY_BASE.curie('equipment_required'),
                   model_uri=SOMA.equipment_required, domain=None, range=Optional[Union[str, list[str]]])

slots.key_reagents = Slot(uri=ASSAY_BASE.key_reagents, name="key_reagents", curie=ASSAY_BASE.curie('key_reagents'),
                   model_uri=SOMA.key_reagents, domain=None, range=Optional[Union[str, list[str]]])

slots.general_procedure = Slot(uri=ASSAY_BASE.general_procedure, name="general_procedure", curie=ASSAY_BASE.curie('general_procedure'),
                   model_uri=SOMA.general_procedure, domain=None, range=Optional[str])

slots.obi_mapping = Slot(uri=ASSAY_BASE.obi_mapping, name="obi_mapping", curie=ASSAY_BASE.curie('obi_mapping'),
                   model_uri=SOMA.obi_mapping, domain=None, range=Optional[Union[str, URIorCURIE]])

slots.exposure_agent = Slot(uri=ASSAY_BASE.exposure_agent, name="exposure_agent", curie=ASSAY_BASE.curie('exposure_agent'),
                   model_uri=SOMA.exposure_agent, domain=None, range=Optional[Union[dict, ChemicalEntityReference]])

slots.exposure_duration = Slot(uri=ASSAY_BASE.exposure_duration, name="exposure_duration", curie=ASSAY_BASE.curie('exposure_duration'),
                   model_uri=SOMA.exposure_duration, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.exposure_concentration = Slot(uri=ASSAY_BASE.exposure_concentration, name="exposure_concentration", curie=ASSAY_BASE.curie('exposure_concentration'),
                   model_uri=SOMA.exposure_concentration, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.timing_post_exposure = Slot(uri=ASSAY_BASE.timing_post_exposure, name="timing_post_exposure", curie=ASSAY_BASE.curie('timing_post_exposure'),
                   model_uri=SOMA.timing_post_exposure, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.cell_line = Slot(uri=ASSAY_BASE.cell_line, name="cell_line", curie=ASSAY_BASE.curie('cell_line'),
                   model_uri=SOMA.cell_line, domain=None, range=Optional[Union[dict, CellLine]])

slots.primary_cell = Slot(uri=ASSAY_BASE.primary_cell, name="primary_cell", curie=ASSAY_BASE.curie('primary_cell'),
                   model_uri=SOMA.primary_cell, domain=None, range=Optional[Union[dict, CellTypeReference]])

slots.anatomical_origin = Slot(uri=ASSAY_BASE.anatomical_origin, name="anatomical_origin", curie=ASSAY_BASE.curie('anatomical_origin'),
                   model_uri=SOMA.anatomical_origin, domain=None, range=Optional[Union[dict, AnatomicalEntityReference]])

slots.cell_culture_growth_mode = Slot(uri=ASSAY_BASE.cell_culture_growth_mode, name="cell_culture_growth_mode", curie=ASSAY_BASE.curie('cell_culture_growth_mode'),
                   model_uri=SOMA.cell_culture_growth_mode, domain=None, range=Optional[Union[str, "CellCultureGrowthModeEnum"]])

slots.culture_conditions = Slot(uri=ASSAY_BASE.culture_conditions, name="culture_conditions", curie=ASSAY_BASE.curie('culture_conditions'),
                   model_uri=SOMA.culture_conditions, domain=None, range=Optional[Union[dict, CellCultureConditions]])

slots.culture_media = Slot(uri=ASSAY_BASE.culture_media, name="culture_media", curie=ASSAY_BASE.curie('culture_media'),
                   model_uri=SOMA.culture_media, domain=None, range=Optional[Union[dict, CellCultureMedium]])

slots.substrate_type = Slot(uri=ASSAY_BASE.substrate_type, name="substrate_type", curie=ASSAY_BASE.curie('substrate_type'),
                   model_uri=SOMA.substrate_type, domain=None, range=Optional[Union[str, "SubstrateTypeEnum"]])

slots.passage_number = Slot(uri=ASSAY_BASE.passage_number, name="passage_number", curie=ASSAY_BASE.curie('passage_number'),
                   model_uri=SOMA.passage_number, domain=None, range=Optional[int])

slots.days_at_air_liquid_interface = Slot(uri=ASSAY_BASE.days_at_air_liquid_interface, name="days_at_air_liquid_interface", curie=ASSAY_BASE.curie('days_at_air_liquid_interface'),
                   model_uri=SOMA.days_at_air_liquid_interface, domain=None, range=Optional[int])

slots.donor_count = Slot(uri=ASSAY_BASE.donor_count, name="donor_count", curie=ASSAY_BASE.curie('donor_count'),
                   model_uri=SOMA.donor_count, domain=None, range=Optional[int])

slots.confluence_level = Slot(uri=ASSAY_BASE.confluence_level, name="confluence_level", curie=ASSAY_BASE.curie('confluence_level'),
                   model_uri=SOMA.confluence_level, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.seeding_density = Slot(uri=ASSAY_BASE.seeding_density, name="seeding_density", curie=ASSAY_BASE.curie('seeding_density'),
                   model_uri=SOMA.seeding_density, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.coating = Slot(uri=ASSAY_BASE.coating, name="coating", curie=ASSAY_BASE.curie('coating'),
                   model_uri=SOMA.coating, domain=None, range=Optional[str])

slots.matrix_composition = Slot(uri=ASSAY_BASE.matrix_composition, name="matrix_composition", curie=ASSAY_BASE.curie('matrix_composition'),
                   model_uri=SOMA.matrix_composition, domain=None, range=Optional[str])

slots.size_range = Slot(uri=ASSAY_BASE.size_range, name="size_range", curie=ASSAY_BASE.curie('size_range'),
                   model_uri=SOMA.size_range, domain=None, range=Optional[Union[dict, QuantityRange]])

slots.organoid_type = Slot(uri=ASSAY_BASE.organoid_type, name="organoid_type", curie=ASSAY_BASE.curie('organoid_type'),
                   model_uri=SOMA.organoid_type, domain=None, range=Optional[str])

slots.cell_type_ratios = Slot(uri=ASSAY_BASE.cell_type_ratios, name="cell_type_ratios", curie=ASSAY_BASE.curie('cell_type_ratios'),
                   model_uri=SOMA.cell_type_ratios, domain=None, range=Optional[Union[str, list[str]]])

slots.tissue_origin = Slot(uri=ASSAY_BASE.tissue_origin, name="tissue_origin", curie=ASSAY_BASE.curie('tissue_origin'),
                   model_uri=SOMA.tissue_origin, domain=None, range=Optional[str])

slots.disease_state = Slot(uri=ASSAY_BASE.disease_state, name="disease_state", curie=ASSAY_BASE.curie('disease_state'),
                   model_uri=SOMA.disease_state, domain=None, range=Optional[str])

slots.supplier = Slot(uri=ASSAY_BASE.supplier, name="supplier", curie=ASSAY_BASE.curie('supplier'),
                   model_uri=SOMA.supplier, domain=None, range=Optional[str])

slots.catalog_number = Slot(uri=ASSAY_BASE.catalog_number, name="catalog_number", curie=ASSAY_BASE.curie('catalog_number'),
                   model_uri=SOMA.catalog_number, domain=None, range=Optional[str])

slots.authentication_method = Slot(uri=ASSAY_BASE.authentication_method, name="authentication_method", curie=ASSAY_BASE.curie('authentication_method'),
                   model_uri=SOMA.authentication_method, domain=None, range=Optional[str])

slots.mycoplasma_status = Slot(uri=ASSAY_BASE.mycoplasma_status, name="mycoplasma_status", curie=ASSAY_BASE.curie('mycoplasma_status'),
                   model_uri=SOMA.mycoplasma_status, domain=None, range=Optional[str])

slots.base_medium = Slot(uri=ASSAY_BASE.base_medium, name="base_medium", curie=ASSAY_BASE.curie('base_medium'),
                   model_uri=SOMA.base_medium, domain=None, range=Optional[str])

slots.serum_type = Slot(uri=ASSAY_BASE.serum_type, name="serum_type", curie=ASSAY_BASE.curie('serum_type'),
                   model_uri=SOMA.serum_type, domain=None, range=Optional[str])

slots.serum_concentration = Slot(uri=ASSAY_BASE.serum_concentration, name="serum_concentration", curie=ASSAY_BASE.curie('serum_concentration'),
                   model_uri=SOMA.serum_concentration, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.supplements = Slot(uri=ASSAY_BASE.supplements, name="supplements", curie=ASSAY_BASE.curie('supplements'),
                   model_uri=SOMA.supplements, domain=None, range=Optional[Union[dict[Union[str, MediumSupplementId], Union[dict, MediumSupplement]], list[Union[dict, MediumSupplement]]]])

slots.osmolality = Slot(uri=ASSAY_BASE.osmolality, name="osmolality", curie=ASSAY_BASE.curie('osmolality'),
                   model_uri=SOMA.osmolality, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.manufacturer = Slot(uri=ASSAY_BASE.manufacturer, name="manufacturer", curie=ASSAY_BASE.curie('manufacturer'),
                   model_uri=SOMA.manufacturer, domain=None, range=Optional[str])

slots.lot_number = Slot(uri=ASSAY_BASE.lot_number, name="lot_number", curie=ASSAY_BASE.curie('lot_number'),
                   model_uri=SOMA.lot_number, domain=None, range=Optional[str])

slots.preparation_date = Slot(uri=ASSAY_BASE.preparation_date, name="preparation_date", curie=ASSAY_BASE.curie('preparation_date'),
                   model_uri=SOMA.preparation_date, domain=None, range=Optional[Union[str, XSDDate]])

slots.supplement_type = Slot(uri=ASSAY_BASE.supplement_type, name="supplement_type", curie=ASSAY_BASE.curie('supplement_type'),
                   model_uri=SOMA.supplement_type, domain=None, range=Optional[Union[str, "SupplementTypeEnum"]])

slots.concentration = Slot(uri=ASSAY_BASE.concentration, name="concentration", curie=ASSAY_BASE.curie('concentration'),
                   model_uri=SOMA.concentration, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.value = Slot(uri=ASSAY_BASE.value, name="value", curie=ASSAY_BASE.curie('value'),
                   model_uri=SOMA.value, domain=None, range=Optional[str])

slots.unit = Slot(uri=ASSAY_BASE.unit, name="unit", curie=ASSAY_BASE.curie('unit'),
                   model_uri=SOMA.unit, domain=None, range=Optional[Union[dict, Unit]])

slots.central_tendency = Slot(uri=ASSAY_BASE.central_tendency, name="central_tendency", curie=ASSAY_BASE.curie('central_tendency'),
                   model_uri=SOMA.central_tendency, domain=None, range=Optional[Union[str, "CentralTendencyEnum"]])

slots.variability = Slot(uri=ASSAY_BASE.variability, name="variability", curie=ASSAY_BASE.curie('variability'),
                   model_uri=SOMA.variability, domain=None, range=Optional[Union[dict, Variability]])

slots.sample_size = Slot(uri=ASSAY_BASE.sample_size, name="sample_size", curie=ASSAY_BASE.curie('sample_size'),
                   model_uri=SOMA.sample_size, domain=None, range=Optional[int])

slots.variability_type = Slot(uri=ASSAY_BASE.variability_type, name="variability_type", curie=ASSAY_BASE.curie('variability_type'),
                   model_uri=SOMA.variability_type, domain=None, range=Optional[Union[str, "VariabilityTypeEnum"]])

slots.lower_bound = Slot(uri=ASSAY_BASE.lower_bound, name="lower_bound", curie=ASSAY_BASE.curie('lower_bound'),
                   model_uri=SOMA.lower_bound, domain=None, range=Optional[str])

slots.upper_bound = Slot(uri=ASSAY_BASE.upper_bound, name="upper_bound", curie=ASSAY_BASE.curie('upper_bound'),
                   model_uri=SOMA.upper_bound, domain=None, range=Optional[str])

slots.min_value = Slot(uri=ASSAY_BASE.min_value, name="min_value", curie=ASSAY_BASE.curie('min_value'),
                   model_uri=SOMA.min_value, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.max_value = Slot(uri=ASSAY_BASE.max_value, name="max_value", curie=ASSAY_BASE.curie('max_value'),
                   model_uri=SOMA.max_value, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.derived_from_assay = Slot(uri=ASSAY_BASE.derived_from_assay, name="derived_from_assay", curie=ASSAY_BASE.curie('derived_from_assay'),
                   model_uri=SOMA.derived_from_assay, domain=None, range=Optional[Union[str, AssayId]])

slots.compared_measurement = Slot(uri=ASSAY_BASE.compared_measurement, name="compared_measurement", curie=ASSAY_BASE.curie('compared_measurement'),
                   model_uri=SOMA.compared_measurement, domain=None, range=Optional[str])

slots.control_output = Slot(uri=ASSAY_BASE.control_output, name="control_output", curie=ASSAY_BASE.curie('control_output'),
                   model_uri=SOMA.control_output, domain=None, range=Optional[Union[str, AssayOutputMeasurementId]])

slots.treated_output = Slot(uri=ASSAY_BASE.treated_output, name="treated_output", curie=ASSAY_BASE.curie('treated_output'),
                   model_uri=SOMA.treated_output, domain=None, range=Optional[Union[str, AssayOutputMeasurementId]])

slots.change_type = Slot(uri=ASSAY_BASE.change_type, name="change_type", curie=ASSAY_BASE.curie('change_type'),
                   model_uri=SOMA.change_type, domain=None, range=Optional[Union[str, "ChangeTypeEnum"]])

slots.change_direction = Slot(uri=ASSAY_BASE.change_direction, name="change_direction", curie=ASSAY_BASE.curie('change_direction'),
                   model_uri=SOMA.change_direction, domain=None, range=Optional[Union[str, "ChangeDirectionEnum"]])

slots.change_value = Slot(uri=ASSAY_BASE.change_value, name="change_value", curie=ASSAY_BASE.curie('change_value'),
                   model_uri=SOMA.change_value, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.p_value = Slot(uri=ASSAY_BASE.p_value, name="p_value", curie=ASSAY_BASE.curie('p_value'),
                   model_uri=SOMA.p_value, domain=None, range=Optional[float])

slots.statistical_test = Slot(uri=ASSAY_BASE.statistical_test, name="statistical_test", curie=ASSAY_BASE.curie('statistical_test'),
                   model_uri=SOMA.statistical_test, domain=None, range=Optional[str])

slots.derivation = Slot(uri=ASSAY_BASE.derivation, name="derivation", curie=ASSAY_BASE.curie('derivation'),
                   model_uri=SOMA.derivation, domain=None, range=Optional[Union[str, "DerivationEnum"]])

slots.beat_frequency_hz = Slot(uri=ASSAY_MICROSCHEMAS.beat_frequency_hz, name="beat_frequency_hz", curie=ASSAY_MICROSCHEMAS.curie('beat_frequency_hz'),
                   model_uri=SOMA.beat_frequency_hz, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.active_area_percentage = Slot(uri=ASSAY_MICROSCHEMAS.active_area_percentage, name="active_area_percentage", curie=ASSAY_MICROSCHEMAS.curie('active_area_percentage'),
                   model_uri=SOMA.active_area_percentage, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.cilia_length = Slot(uri=ASSAY_MICROSCHEMAS.cilia_length, name="cilia_length", curie=ASSAY_MICROSCHEMAS.curie('cilia_length'),
                   model_uri=SOMA.cilia_length, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.cilia_per_cell = Slot(uri=ASSAY_MICROSCHEMAS.cilia_per_cell, name="cilia_per_cell", curie=ASSAY_MICROSCHEMAS.curie('cilia_per_cell'),
                   model_uri=SOMA.cilia_per_cell, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.percentage_ciliated_cells = Slot(uri=ASSAY_MICROSCHEMAS.percentage_ciliated_cells, name="percentage_ciliated_cells", curie=ASSAY_MICROSCHEMAS.curie('percentage_ciliated_cells'),
                   model_uri=SOMA.percentage_ciliated_cells, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.ciliary_motion_patterns = Slot(uri=ASSAY_MICROSCHEMAS.ciliary_motion_patterns, name="ciliary_motion_patterns", curie=ASSAY_MICROSCHEMAS.curie('ciliary_motion_patterns'),
                   model_uri=SOMA.ciliary_motion_patterns, domain=None, range=Optional[Union[str, "CiliaryMotionPatternEnum"]])

slots.ciliary_beat_amplitude = Slot(uri=ASSAY_MICROSCHEMAS.ciliary_beat_amplitude, name="ciliary_beat_amplitude", curie=ASSAY_MICROSCHEMAS.curie('ciliary_beat_amplitude'),
                   model_uri=SOMA.ciliary_beat_amplitude, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.analysis_software = Slot(uri=ASSAY_MICROSCHEMAS.analysis_software, name="analysis_software", curie=ASSAY_MICROSCHEMAS.curie('analysis_software'),
                   model_uri=SOMA.analysis_software, domain=None, range=Optional[str])

slots.airway_region = Slot(uri=ASSAY_MICROSCHEMAS.airway_region, name="airway_region", curie=ASSAY_MICROSCHEMAS.curie('airway_region'),
                   model_uri=SOMA.airway_region, domain=None, range=Optional[str])

slots.asl_height_um = Slot(uri=ASSAY_MICROSCHEMAS.asl_height_um, name="asl_height_um", curie=ASSAY_MICROSCHEMAS.curie('asl_height_um'),
                   model_uri=SOMA.asl_height_um, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.periciliary_layer_depth = Slot(uri=ASSAY_MICROSCHEMAS.periciliary_layer_depth, name="periciliary_layer_depth", curie=ASSAY_MICROSCHEMAS.curie('periciliary_layer_depth'),
                   model_uri=SOMA.periciliary_layer_depth, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.mucus_layer_thickness = Slot(uri=ASSAY_MICROSCHEMAS.mucus_layer_thickness, name="mucus_layer_thickness", curie=ASSAY_MICROSCHEMAS.curie('mucus_layer_thickness'),
                   model_uri=SOMA.mucus_layer_thickness, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.ion_composition = Slot(uri=ASSAY_MICROSCHEMAS.ion_composition, name="ion_composition", curie=ASSAY_MICROSCHEMAS.curie('ion_composition'),
                   model_uri=SOMA.ion_composition, domain=None, range=Optional[str])

slots.asl_ph = Slot(uri=ASSAY_MICROSCHEMAS.asl_ph, name="asl_ph", curie=ASSAY_MICROSCHEMAS.curie('asl_ph'),
                   model_uri=SOMA.asl_ph, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.transport_rate = Slot(uri=ASSAY_MICROSCHEMAS.transport_rate, name="transport_rate", curie=ASSAY_MICROSCHEMAS.curie('transport_rate'),
                   model_uri=SOMA.transport_rate, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.transport_directionality = Slot(uri=ASSAY_MICROSCHEMAS.transport_directionality, name="transport_directionality", curie=ASSAY_MICROSCHEMAS.curie('transport_directionality'),
                   model_uri=SOMA.transport_directionality, domain=None, range=Optional[Union[str, "DirectionalityEnum"]])

slots.percentage_active_transport = Slot(uri=ASSAY_MICROSCHEMAS.percentage_active_transport, name="percentage_active_transport", curie=ASSAY_MICROSCHEMAS.curie('percentage_active_transport'),
                   model_uri=SOMA.percentage_active_transport, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.particle_clearance_time = Slot(uri=ASSAY_MICROSCHEMAS.particle_clearance_time, name="particle_clearance_time", curie=ASSAY_MICROSCHEMAS.curie('particle_clearance_time'),
                   model_uri=SOMA.particle_clearance_time, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.mucus_composition = Slot(uri=ASSAY_MICROSCHEMAS.mucus_composition, name="mucus_composition", curie=ASSAY_MICROSCHEMAS.curie('mucus_composition'),
                   model_uri=SOMA.mucus_composition, domain=None, range=Optional[str])

slots.reactive_oxygen_species = Slot(uri=ASSAY_MICROSCHEMAS.reactive_oxygen_species, name="reactive_oxygen_species", curie=ASSAY_MICROSCHEMAS.curie('reactive_oxygen_species'),
                   model_uri=SOMA.reactive_oxygen_species, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.ros_probe_type = Slot(uri=ASSAY_MICROSCHEMAS.ros_probe_type, name="ros_probe_type", curie=ASSAY_MICROSCHEMAS.curie('ros_probe_type'),
                   model_uri=SOMA.ros_probe_type, domain=None, range=Optional[str])

slots.lipid_peroxidation = Slot(uri=ASSAY_MICROSCHEMAS.lipid_peroxidation, name="lipid_peroxidation", curie=ASSAY_MICROSCHEMAS.curie('lipid_peroxidation'),
                   model_uri=SOMA.lipid_peroxidation, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.malondialdehyde_level = Slot(uri=ASSAY_MICROSCHEMAS.malondialdehyde_level, name="malondialdehyde_level", curie=ASSAY_MICROSCHEMAS.curie('malondialdehyde_level'),
                   model_uri=SOMA.malondialdehyde_level, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.four_hydroxynonenal_level = Slot(uri=ASSAY_MICROSCHEMAS.four_hydroxynonenal_level, name="four_hydroxynonenal_level", curie=ASSAY_MICROSCHEMAS.curie('four_hydroxynonenal_level'),
                   model_uri=SOMA.four_hydroxynonenal_level, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.eight_isoprostane_level = Slot(uri=ASSAY_MICROSCHEMAS.eight_isoprostane_level, name="eight_isoprostane_level", curie=ASSAY_MICROSCHEMAS.curie('eight_isoprostane_level'),
                   model_uri=SOMA.eight_isoprostane_level, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.protein_oxidation_markers = Slot(uri=ASSAY_MICROSCHEMAS.protein_oxidation_markers, name="protein_oxidation_markers", curie=ASSAY_MICROSCHEMAS.curie('protein_oxidation_markers'),
                   model_uri=SOMA.protein_oxidation_markers, domain=None, range=Optional[Union[str, list[str]]])

slots.protein_carbonyl_content = Slot(uri=ASSAY_MICROSCHEMAS.protein_carbonyl_content, name="protein_carbonyl_content", curie=ASSAY_MICROSCHEMAS.curie('protein_carbonyl_content'),
                   model_uri=SOMA.protein_carbonyl_content, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.nitrotyrosine_level = Slot(uri=ASSAY_MICROSCHEMAS.nitrotyrosine_level, name="nitrotyrosine_level", curie=ASSAY_MICROSCHEMAS.curie('nitrotyrosine_level'),
                   model_uri=SOMA.nitrotyrosine_level, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.dna_damage_markers = Slot(uri=ASSAY_MICROSCHEMAS.dna_damage_markers, name="dna_damage_markers", curie=ASSAY_MICROSCHEMAS.curie('dna_damage_markers'),
                   model_uri=SOMA.dna_damage_markers, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.eight_ohdg_level = Slot(uri=ASSAY_MICROSCHEMAS.eight_ohdg_level, name="eight_ohdg_level", curie=ASSAY_MICROSCHEMAS.curie('eight_ohdg_level'),
                   model_uri=SOMA.eight_ohdg_level, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.antioxidant_capacity = Slot(uri=ASSAY_MICROSCHEMAS.antioxidant_capacity, name="antioxidant_capacity", curie=ASSAY_MICROSCHEMAS.curie('antioxidant_capacity'),
                   model_uri=SOMA.antioxidant_capacity, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.glutathione_ratio = Slot(uri=ASSAY_MICROSCHEMAS.glutathione_ratio, name="glutathione_ratio", curie=ASSAY_MICROSCHEMAS.curie('glutathione_ratio'),
                   model_uri=SOMA.glutathione_ratio, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.antioxidant_enzyme_activities = Slot(uri=ASSAY_MICROSCHEMAS.antioxidant_enzyme_activities, name="antioxidant_enzyme_activities", curie=ASSAY_MICROSCHEMAS.curie('antioxidant_enzyme_activities'),
                   model_uri=SOMA.antioxidant_enzyme_activities, domain=None, range=Optional[str])

slots.superoxide_dismutase_activity = Slot(uri=ASSAY_MICROSCHEMAS.superoxide_dismutase_activity, name="superoxide_dismutase_activity", curie=ASSAY_MICROSCHEMAS.curie('superoxide_dismutase_activity'),
                   model_uri=SOMA.superoxide_dismutase_activity, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.catalase_activity = Slot(uri=ASSAY_MICROSCHEMAS.catalase_activity, name="catalase_activity", curie=ASSAY_MICROSCHEMAS.curie('catalase_activity'),
                   model_uri=SOMA.catalase_activity, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.glutathione_peroxidase_activity = Slot(uri=ASSAY_MICROSCHEMAS.glutathione_peroxidase_activity, name="glutathione_peroxidase_activity", curie=ASSAY_MICROSCHEMAS.curie('glutathione_peroxidase_activity'),
                   model_uri=SOMA.glutathione_peroxidase_activity, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.total_antioxidant_capacity = Slot(uri=ASSAY_MICROSCHEMAS.total_antioxidant_capacity, name="total_antioxidant_capacity", curie=ASSAY_MICROSCHEMAS.curie('total_antioxidant_capacity'),
                   model_uri=SOMA.total_antioxidant_capacity, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.nrf2_activation = Slot(uri=ASSAY_MICROSCHEMAS.nrf2_activation, name="nrf2_activation", curie=ASSAY_MICROSCHEMAS.curie('nrf2_activation'),
                   model_uri=SOMA.nrf2_activation, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.detection_method_details = Slot(uri=ASSAY_MICROSCHEMAS.detection_method_details, name="detection_method_details", curie=ASSAY_MICROSCHEMAS.curie('detection_method_details'),
                   model_uri=SOMA.detection_method_details, domain=None, range=Optional[Union[str, list[str]]])

slots.cftr_chloride_secretion = Slot(uri=ASSAY_MICROSCHEMAS.cftr_chloride_secretion, name="cftr_chloride_secretion", curie=ASSAY_MICROSCHEMAS.curie('cftr_chloride_secretion'),
                   model_uri=SOMA.cftr_chloride_secretion, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.cftr_forskolin_response = Slot(uri=ASSAY_MICROSCHEMAS.cftr_forskolin_response, name="cftr_forskolin_response", curie=ASSAY_MICROSCHEMAS.curie('cftr_forskolin_response'),
                   model_uri=SOMA.cftr_forskolin_response, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.inhibitor_sensitive_current = Slot(uri=ASSAY_MICROSCHEMAS.inhibitor_sensitive_current, name="inhibitor_sensitive_current", curie=ASSAY_MICROSCHEMAS.curie('inhibitor_sensitive_current'),
                   model_uri=SOMA.inhibitor_sensitive_current, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.cftr_specific_current = Slot(uri=ASSAY_MICROSCHEMAS.cftr_specific_current, name="cftr_specific_current", curie=ASSAY_MICROSCHEMAS.curie('cftr_specific_current'),
                   model_uri=SOMA.cftr_specific_current, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.sweat_chloride_concentration = Slot(uri=ASSAY_MICROSCHEMAS.sweat_chloride_concentration, name="sweat_chloride_concentration", curie=ASSAY_MICROSCHEMAS.curie('sweat_chloride_concentration'),
                   model_uri=SOMA.sweat_chloride_concentration, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.nasal_potential_difference = Slot(uri=ASSAY_MICROSCHEMAS.nasal_potential_difference, name="nasal_potential_difference", curie=ASSAY_MICROSCHEMAS.curie('nasal_potential_difference'),
                   model_uri=SOMA.nasal_potential_difference, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.stimulation_agent = Slot(uri=ASSAY_MICROSCHEMAS.stimulation_agent, name="stimulation_agent", curie=ASSAY_MICROSCHEMAS.curie('stimulation_agent'),
                   model_uri=SOMA.stimulation_agent, domain=None, range=Optional[str])

slots.inhibitor_used = Slot(uri=ASSAY_MICROSCHEMAS.inhibitor_used, name="inhibitor_used", curie=ASSAY_MICROSCHEMAS.curie('inhibitor_used'),
                   model_uri=SOMA.inhibitor_used, domain=None, range=Optional[str])

slots.egfr_phosphorylation_y1068 = Slot(uri=ASSAY_MICROSCHEMAS.egfr_phosphorylation_y1068, name="egfr_phosphorylation_y1068", curie=ASSAY_MICROSCHEMAS.curie('egfr_phosphorylation_y1068'),
                   model_uri=SOMA.egfr_phosphorylation_y1068, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.egfr_phosphorylation_y1173 = Slot(uri=ASSAY_MICROSCHEMAS.egfr_phosphorylation_y1173, name="egfr_phosphorylation_y1173", curie=ASSAY_MICROSCHEMAS.curie('egfr_phosphorylation_y1173'),
                   model_uri=SOMA.egfr_phosphorylation_y1173, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.total_egfr_protein = Slot(uri=ASSAY_MICROSCHEMAS.total_egfr_protein, name="total_egfr_protein", curie=ASSAY_MICROSCHEMAS.curie('total_egfr_protein'),
                   model_uri=SOMA.total_egfr_protein, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.downstream_kinase_activation = Slot(uri=ASSAY_MICROSCHEMAS.downstream_kinase_activation, name="downstream_kinase_activation", curie=ASSAY_MICROSCHEMAS.curie('downstream_kinase_activation'),
                   model_uri=SOMA.downstream_kinase_activation, domain=None, range=Optional[str])

slots.erk_phosphorylation = Slot(uri=ASSAY_MICROSCHEMAS.erk_phosphorylation, name="erk_phosphorylation", curie=ASSAY_MICROSCHEMAS.curie('erk_phosphorylation'),
                   model_uri=SOMA.erk_phosphorylation, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.akt_phosphorylation = Slot(uri=ASSAY_MICROSCHEMAS.akt_phosphorylation, name="akt_phosphorylation", curie=ASSAY_MICROSCHEMAS.curie('akt_phosphorylation'),
                   model_uri=SOMA.akt_phosphorylation, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.pathway_biomarkers = Slot(uri=ASSAY_MICROSCHEMAS.pathway_biomarkers, name="pathway_biomarkers", curie=ASSAY_MICROSCHEMAS.curie('pathway_biomarkers'),
                   model_uri=SOMA.pathway_biomarkers, domain=None, range=Optional[Union[str, list[str]]])

slots.egfr_ligand_expression = Slot(uri=ASSAY_MICROSCHEMAS.egfr_ligand_expression, name="egfr_ligand_expression", curie=ASSAY_MICROSCHEMAS.curie('egfr_ligand_expression'),
                   model_uri=SOMA.egfr_ligand_expression, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.egfr_membrane_localization = Slot(uri=ASSAY_MICROSCHEMAS.egfr_membrane_localization, name="egfr_membrane_localization", curie=ASSAY_MICROSCHEMAS.curie('egfr_membrane_localization'),
                   model_uri=SOMA.egfr_membrane_localization, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.normalization_reference = Slot(uri=ASSAY_MICROSCHEMAS.normalization_reference, name="normalization_reference", curie=ASSAY_MICROSCHEMAS.curie('normalization_reference'),
                   model_uri=SOMA.normalization_reference, domain=None, range=Optional[str])

slots.phosphorylation_site = Slot(uri=ASSAY_MICROSCHEMAS.phosphorylation_site, name="phosphorylation_site", curie=ASSAY_MICROSCHEMAS.curie('phosphorylation_site'),
                   model_uri=SOMA.phosphorylation_site, domain=None, range=Optional[str])

slots.goblet_cell_count = Slot(uri=ASSAY_MICROSCHEMAS.goblet_cell_count, name="goblet_cell_count", curie=ASSAY_MICROSCHEMAS.curie('goblet_cell_count'),
                   model_uri=SOMA.goblet_cell_count, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.goblet_cell_percentage = Slot(uri=ASSAY_MICROSCHEMAS.goblet_cell_percentage, name="goblet_cell_percentage", curie=ASSAY_MICROSCHEMAS.curie('goblet_cell_percentage'),
                   model_uri=SOMA.goblet_cell_percentage, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.muc5ac_mrna_expression = Slot(uri=ASSAY_MICROSCHEMAS.muc5ac_mrna_expression, name="muc5ac_mrna_expression", curie=ASSAY_MICROSCHEMAS.curie('muc5ac_mrna_expression'),
                   model_uri=SOMA.muc5ac_mrna_expression, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.muc5ac_protein_expression = Slot(uri=ASSAY_MICROSCHEMAS.muc5ac_protein_expression, name="muc5ac_protein_expression", curie=ASSAY_MICROSCHEMAS.curie('muc5ac_protein_expression'),
                   model_uri=SOMA.muc5ac_protein_expression, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.muc5b_mrna_expression = Slot(uri=ASSAY_MICROSCHEMAS.muc5b_mrna_expression, name="muc5b_mrna_expression", curie=ASSAY_MICROSCHEMAS.curie('muc5b_mrna_expression'),
                   model_uri=SOMA.muc5b_mrna_expression, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.muc5b_protein_expression = Slot(uri=ASSAY_MICROSCHEMAS.muc5b_protein_expression, name="muc5b_protein_expression", curie=ASSAY_MICROSCHEMAS.curie('muc5b_protein_expression'),
                   model_uri=SOMA.muc5b_protein_expression, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.muc5ac_muc5b_ratio = Slot(uri=ASSAY_MICROSCHEMAS.muc5ac_muc5b_ratio, name="muc5ac_muc5b_ratio", curie=ASSAY_MICROSCHEMAS.curie('muc5ac_muc5b_ratio'),
                   model_uri=SOMA.muc5ac_muc5b_ratio, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.mucin_protein_concentration = Slot(uri=ASSAY_MICROSCHEMAS.mucin_protein_concentration, name="mucin_protein_concentration", curie=ASSAY_MICROSCHEMAS.curie('mucin_protein_concentration'),
                   model_uri=SOMA.mucin_protein_concentration, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.mucin_secretion_rate = Slot(uri=ASSAY_MICROSCHEMAS.mucin_secretion_rate, name="mucin_secretion_rate", curie=ASSAY_MICROSCHEMAS.curie('mucin_secretion_rate'),
                   model_uri=SOMA.mucin_secretion_rate, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.percent_solids = Slot(uri=ASSAY_MICROSCHEMAS.percent_solids, name="percent_solids", curie=ASSAY_MICROSCHEMAS.curie('percent_solids'),
                   model_uri=SOMA.percent_solids, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.goblet_to_ciliated_ratio = Slot(uri=ASSAY_MICROSCHEMAS.goblet_to_ciliated_ratio, name="goblet_to_ciliated_ratio", curie=ASSAY_MICROSCHEMAS.curie('goblet_to_ciliated_ratio'),
                   model_uri=SOMA.goblet_to_ciliated_ratio, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.mucus_viscosity = Slot(uri=ASSAY_MICROSCHEMAS.mucus_viscosity, name="mucus_viscosity", curie=ASSAY_MICROSCHEMAS.curie('mucus_viscosity'),
                   model_uri=SOMA.mucus_viscosity, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.imaging_protocol = Slot(uri=ASSAY_MICROSCHEMAS.imaging_protocol, name="imaging_protocol", curie=ASSAY_MICROSCHEMAS.curie('imaging_protocol'),
                   model_uri=SOMA.imaging_protocol, domain=None, range=Optional[Union[dict, ImagingProtocol]])

slots.staining_protocol = Slot(uri=ASSAY_MICROSCHEMAS.staining_protocol, name="staining_protocol", curie=ASSAY_MICROSCHEMAS.curie('staining_protocol'),
                   model_uri=SOMA.staining_protocol, domain=None, range=Optional[Union[dict, StainingProtocol]])

slots.molecular_protocol = Slot(uri=ASSAY_MICROSCHEMAS.molecular_protocol, name="molecular_protocol", curie=ASSAY_MICROSCHEMAS.curie('molecular_protocol'),
                   model_uri=SOMA.molecular_protocol, domain=None, range=Optional[Union[dict, MolecularAssayProtocol]])

slots.spirometry_protocol = Slot(uri=ASSAY_MICROSCHEMAS.spirometry_protocol, name="spirometry_protocol", curie=ASSAY_MICROSCHEMAS.curie('spirometry_protocol'),
                   model_uri=SOMA.spirometry_protocol, domain=None, range=Optional[Union[dict, SpirometryProtocol]])

slots.neutrophil_percentage = Slot(uri=ASSAY_MICROSCHEMAS.neutrophil_percentage, name="neutrophil_percentage", curie=ASSAY_MICROSCHEMAS.curie('neutrophil_percentage'),
                   model_uri=SOMA.neutrophil_percentage, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.eosinophil_percentage = Slot(uri=ASSAY_MICROSCHEMAS.eosinophil_percentage, name="eosinophil_percentage", curie=ASSAY_MICROSCHEMAS.curie('eosinophil_percentage'),
                   model_uri=SOMA.eosinophil_percentage, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.macrophage_percentage = Slot(uri=ASSAY_MICROSCHEMAS.macrophage_percentage, name="macrophage_percentage", curie=ASSAY_MICROSCHEMAS.curie('macrophage_percentage'),
                   model_uri=SOMA.macrophage_percentage, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.lymphocyte_percentage = Slot(uri=ASSAY_MICROSCHEMAS.lymphocyte_percentage, name="lymphocyte_percentage", curie=ASSAY_MICROSCHEMAS.curie('lymphocyte_percentage'),
                   model_uri=SOMA.lymphocyte_percentage, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.total_cell_count = Slot(uri=ASSAY_MICROSCHEMAS.total_cell_count, name="total_cell_count", curie=ASSAY_MICROSCHEMAS.curie('total_cell_count'),
                   model_uri=SOMA.total_cell_count, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.il6_concentration = Slot(uri=ASSAY_MICROSCHEMAS.il6_concentration, name="il6_concentration", curie=ASSAY_MICROSCHEMAS.curie('il6_concentration'),
                   model_uri=SOMA.il6_concentration, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.il8_concentration = Slot(uri=ASSAY_MICROSCHEMAS.il8_concentration, name="il8_concentration", curie=ASSAY_MICROSCHEMAS.curie('il8_concentration'),
                   model_uri=SOMA.il8_concentration, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.tnf_alpha_concentration = Slot(uri=ASSAY_MICROSCHEMAS.tnf_alpha_concentration, name="tnf_alpha_concentration", curie=ASSAY_MICROSCHEMAS.curie('tnf_alpha_concentration'),
                   model_uri=SOMA.tnf_alpha_concentration, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.il1_beta_concentration = Slot(uri=ASSAY_MICROSCHEMAS.il1_beta_concentration, name="il1_beta_concentration", curie=ASSAY_MICROSCHEMAS.curie('il1_beta_concentration'),
                   model_uri=SOMA.il1_beta_concentration, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.total_protein_concentration = Slot(uri=ASSAY_MICROSCHEMAS.total_protein_concentration, name="total_protein_concentration", curie=ASSAY_MICROSCHEMAS.curie('total_protein_concentration'),
                   model_uri=SOMA.total_protein_concentration, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.alpha_diversity = Slot(uri=ASSAY_MICROSCHEMAS.alpha_diversity, name="alpha_diversity", curie=ASSAY_MICROSCHEMAS.curie('alpha_diversity'),
                   model_uri=SOMA.alpha_diversity, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.beta_diversity = Slot(uri=ASSAY_MICROSCHEMAS.beta_diversity, name="beta_diversity", curie=ASSAY_MICROSCHEMAS.curie('beta_diversity'),
                   model_uri=SOMA.beta_diversity, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.bacterial_load = Slot(uri=ASSAY_MICROSCHEMAS.bacterial_load, name="bacterial_load", curie=ASSAY_MICROSCHEMAS.curie('bacterial_load'),
                   model_uri=SOMA.bacterial_load, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.cell_free_dna = Slot(uri=ASSAY_MICROSCHEMAS.cell_free_dna, name="cell_free_dna", curie=ASSAY_MICROSCHEMAS.curie('cell_free_dna'),
                   model_uri=SOMA.cell_free_dna, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.fev1 = Slot(uri=ASSAY_MICROSCHEMAS.fev1, name="fev1", curie=ASSAY_MICROSCHEMAS.curie('fev1'),
                   model_uri=SOMA.fev1, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.fvc = Slot(uri=ASSAY_MICROSCHEMAS.fvc, name="fvc", curie=ASSAY_MICROSCHEMAS.curie('fvc'),
                   model_uri=SOMA.fvc, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.reference_dataset = Slot(uri=ASSAY_MICROSCHEMAS.reference_dataset, name="reference_dataset", curie=ASSAY_MICROSCHEMAS.curie('reference_dataset'),
                   model_uri=SOMA.reference_dataset, domain=None, range=Optional[str])

slots.fev1_fvc_ratio = Slot(uri=ASSAY_MICROSCHEMAS.fev1_fvc_ratio, name="fev1_fvc_ratio", curie=ASSAY_MICROSCHEMAS.curie('fev1_fvc_ratio'),
                   model_uri=SOMA.fev1_fvc_ratio, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.feno = Slot(uri=ASSAY_MICROSCHEMAS.feno, name="feno", curie=ASSAY_MICROSCHEMAS.curie('feno'),
                   model_uri=SOMA.feno, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.decline_rate = Slot(uri=ASSAY_MICROSCHEMAS.decline_rate, name="decline_rate", curie=ASSAY_MICROSCHEMAS.curie('decline_rate'),
                   model_uri=SOMA.decline_rate, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.bronchodilator_response = Slot(uri=ASSAY_MICROSCHEMAS.bronchodilator_response, name="bronchodilator_response", curie=ASSAY_MICROSCHEMAS.curie('bronchodilator_response'),
                   model_uri=SOMA.bronchodilator_response, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.dlco = Slot(uri=ASSAY_MICROSCHEMAS.dlco, name="dlco", curie=ASSAY_MICROSCHEMAS.curie('dlco'),
                   model_uri=SOMA.dlco, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.hemoglobin_level = Slot(uri=ASSAY_MICROSCHEMAS.hemoglobin_level, name="hemoglobin_level", curie=ASSAY_MICROSCHEMAS.curie('hemoglobin_level'),
                   model_uri=SOMA.hemoglobin_level, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.recent_respiratory_illness = Slot(uri=ASSAY_MICROSCHEMAS.recent_respiratory_illness, name="recent_respiratory_illness", curie=ASSAY_MICROSCHEMAS.curie('recent_respiratory_illness'),
                   model_uri=SOMA.recent_respiratory_illness, domain=None, range=Optional[str])

slots.peak_expiratory_flow = Slot(uri=ASSAY_MICROSCHEMAS.peak_expiratory_flow, name="peak_expiratory_flow", curie=ASSAY_MICROSCHEMAS.curie('peak_expiratory_flow'),
                   model_uri=SOMA.peak_expiratory_flow, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.fef25_75 = Slot(uri=ASSAY_MICROSCHEMAS.fef25_75, name="fef25_75", curie=ASSAY_MICROSCHEMAS.curie('fef25_75'),
                   model_uri=SOMA.fef25_75, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.total_lung_capacity = Slot(uri=ASSAY_MICROSCHEMAS.total_lung_capacity, name="total_lung_capacity", curie=ASSAY_MICROSCHEMAS.curie('total_lung_capacity'),
                   model_uri=SOMA.total_lung_capacity, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.functional_residual_capacity = Slot(uri=ASSAY_MICROSCHEMAS.functional_residual_capacity, name="functional_residual_capacity", curie=ASSAY_MICROSCHEMAS.curie('functional_residual_capacity'),
                   model_uri=SOMA.functional_residual_capacity, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.residual_volume = Slot(uri=ASSAY_MICROSCHEMAS.residual_volume, name="residual_volume", curie=ASSAY_MICROSCHEMAS.curie('residual_volume'),
                   model_uri=SOMA.residual_volume, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.lung_compliance = Slot(uri=ASSAY_MICROSCHEMAS.lung_compliance, name="lung_compliance", curie=ASSAY_MICROSCHEMAS.curie('lung_compliance'),
                   model_uri=SOMA.lung_compliance, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.lung_elastance = Slot(uri=ASSAY_MICROSCHEMAS.lung_elastance, name="lung_elastance", curie=ASSAY_MICROSCHEMAS.curie('lung_elastance'),
                   model_uri=SOMA.lung_elastance, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.lung_resistance = Slot(uri=ASSAY_MICROSCHEMAS.lung_resistance, name="lung_resistance", curie=ASSAY_MICROSCHEMAS.curie('lung_resistance'),
                   model_uri=SOMA.lung_resistance, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.foxj1_mrna_expression = Slot(uri=ASSAY_MICROSCHEMAS.foxj1_mrna_expression, name="foxj1_mrna_expression", curie=ASSAY_MICROSCHEMAS.curie('foxj1_mrna_expression'),
                   model_uri=SOMA.foxj1_mrna_expression, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.foxj1_protein_expression = Slot(uri=ASSAY_MICROSCHEMAS.foxj1_protein_expression, name="foxj1_protein_expression", curie=ASSAY_MICROSCHEMAS.curie('foxj1_protein_expression'),
                   model_uri=SOMA.foxj1_protein_expression, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.foxj1_positive_cell_percentage = Slot(uri=ASSAY_MICROSCHEMAS.foxj1_positive_cell_percentage, name="foxj1_positive_cell_percentage", curie=ASSAY_MICROSCHEMAS.curie('foxj1_positive_cell_percentage'),
                   model_uri=SOMA.foxj1_positive_cell_percentage, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.foxj1_nuclear_localization = Slot(uri=ASSAY_MICROSCHEMAS.foxj1_nuclear_localization, name="foxj1_nuclear_localization", curie=ASSAY_MICROSCHEMAS.curie('foxj1_nuclear_localization'),
                   model_uri=SOMA.foxj1_nuclear_localization, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.target_gene = Slot(uri=ASSAY_MICROSCHEMAS.target_gene, name="target_gene", curie=ASSAY_MICROSCHEMAS.curie('target_gene'),
                   model_uri=SOMA.target_gene, domain=None, range=Optional[Union[str, URIorCURIE]])

slots.mrna_level = Slot(uri=ASSAY_MICROSCHEMAS.mrna_level, name="mrna_level", curie=ASSAY_MICROSCHEMAS.curie('mrna_level'),
                   model_uri=SOMA.mrna_level, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.protein_level = Slot(uri=ASSAY_MICROSCHEMAS.protein_level, name="protein_level", curie=ASSAY_MICROSCHEMAS.curie('protein_level'),
                   model_uri=SOMA.protein_level, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.percentage_positive_cells = Slot(uri=ASSAY_MICROSCHEMAS.percentage_positive_cells, name="percentage_positive_cells", curie=ASSAY_MICROSCHEMAS.curie('percentage_positive_cells'),
                   model_uri=SOMA.percentage_positive_cells, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.gene_expression_method = Slot(uri=ASSAY_MICROSCHEMAS.gene_expression_method, name="gene_expression_method", curie=ASSAY_MICROSCHEMAS.curie('gene_expression_method'),
                   model_uri=SOMA.gene_expression_method, domain=None, range=Optional[str])

slots.model_type = Slot(uri=DOSIMETRY.model_type, name="model_type", curie=DOSIMETRY.curie('model_type'),
                   model_uri=SOMA.model_type, domain=None, range=Optional[Union[str, "ModelTypeEnum"]])

slots.model_version = Slot(uri=DOSIMETRY.model_version, name="model_version", curie=DOSIMETRY.curie('model_version'),
                   model_uri=SOMA.model_version, domain=None, range=Optional[str])

slots.model_citation = Slot(uri=DOSIMETRY.model_citation, name="model_citation", curie=DOSIMETRY.curie('model_citation'),
                   model_uri=SOMA.model_citation, domain=None, range=Optional[str])

slots.default_parameters = Slot(uri=DOSIMETRY.default_parameters, name="default_parameters", curie=DOSIMETRY.curie('default_parameters'),
                   model_uri=SOMA.default_parameters, domain=None, range=Optional[Union[Union[dict, ModelParameter], list[Union[dict, ModelParameter]]]])

slots.uses_model = Slot(uri=DOSIMETRY.uses_model, name="uses_model", curie=DOSIMETRY.curie('uses_model'),
                   model_uri=SOMA.uses_model, domain=None, range=Optional[Union[str, ComputationalModelId]])

slots.input_study_subject = Slot(uri=DOSIMETRY.input_study_subject, name="input_study_subject", curie=DOSIMETRY.curie('input_study_subject'),
                   model_uri=SOMA.input_study_subject, domain=None, range=Optional[Union[dict, StudySubject]])

slots.input_exposure_condition = Slot(uri=DOSIMETRY.input_exposure_condition, name="input_exposure_condition", curie=DOSIMETRY.curie('input_exposure_condition'),
                   model_uri=SOMA.input_exposure_condition, domain=None, range=Optional[Union[dict, DosimetryExposureCondition]])

slots.output_study_subject = Slot(uri=DOSIMETRY.output_study_subject, name="output_study_subject", curie=DOSIMETRY.curie('output_study_subject'),
                   model_uri=SOMA.output_study_subject, domain=None, range=Optional[Union[dict, StudySubject]])

slots.output_exposure_condition = Slot(uri=DOSIMETRY.output_exposure_condition, name="output_exposure_condition", curie=DOSIMETRY.curie('output_exposure_condition'),
                   model_uri=SOMA.output_exposure_condition, domain=None, range=Optional[Union[dict, DosimetryExposureCondition]])

slots.model_parameters = Slot(uri=DOSIMETRY.model_parameters, name="model_parameters", curie=DOSIMETRY.curie('model_parameters'),
                   model_uri=SOMA.model_parameters, domain=None, range=Optional[Union[Union[dict, ModelParameter], list[Union[dict, ModelParameter]]]])

slots.model_assumptions = Slot(uri=DOSIMETRY.model_assumptions, name="model_assumptions", curie=DOSIMETRY.curie('model_assumptions'),
                   model_uri=SOMA.model_assumptions, domain=None, range=Optional[Union[Union[dict, ModelAssumption], list[Union[dict, ModelAssumption]]]])

slots.dose_outputs = Slot(uri=DOSIMETRY.dose_outputs, name="dose_outputs", curie=DOSIMETRY.curie('dose_outputs'),
                   model_uri=SOMA.dose_outputs, domain=None, range=Optional[Union[Union[dict, DoseMeasurement], list[Union[dict, DoseMeasurement]]]])

slots.parameter_name = Slot(uri=DOSIMETRY.parameter_name, name="parameter_name", curie=DOSIMETRY.curie('parameter_name'),
                   model_uri=SOMA.parameter_name, domain=None, range=Optional[str])

slots.parameter_value = Slot(uri=DOSIMETRY.parameter_value, name="parameter_value", curie=DOSIMETRY.curie('parameter_value'),
                   model_uri=SOMA.parameter_value, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.value_provenance = Slot(uri=DOSIMETRY.value_provenance, name="value_provenance", curie=DOSIMETRY.curie('value_provenance'),
                   model_uri=SOMA.value_provenance, domain=None, range=Optional[Union[str, "ValueProvenanceEnum"]])

slots.provenance_source = Slot(uri=DOSIMETRY.provenance_source, name="provenance_source", curie=DOSIMETRY.curie('provenance_source'),
                   model_uri=SOMA.provenance_source, domain=None, range=Optional[str])

slots.sensitivity_rank = Slot(uri=DOSIMETRY.sensitivity_rank, name="sensitivity_rank", curie=DOSIMETRY.curie('sensitivity_rank'),
                   model_uri=SOMA.sensitivity_rank, domain=None, range=Optional[int])

slots.assumption_statement = Slot(uri=DOSIMETRY.assumption_statement, name="assumption_statement", curie=DOSIMETRY.curie('assumption_statement'),
                   model_uri=SOMA.assumption_statement, domain=None, range=Optional[str])

slots.assumption_basis = Slot(uri=DOSIMETRY.assumption_basis, name="assumption_basis", curie=DOSIMETRY.curie('assumption_basis'),
                   model_uri=SOMA.assumption_basis, domain=None, range=Optional[str])

slots.dose_quantity_type = Slot(uri=DOSIMETRY.dose_quantity_type, name="dose_quantity_type", curie=DOSIMETRY.curie('dose_quantity_type'),
                   model_uri=SOMA.dose_quantity_type, domain=None, range=Optional[Union[str, "DoseQuantityEnum"]])

slots.dose_value = Slot(uri=DOSIMETRY.dose_value, name="dose_value", curie=DOSIMETRY.curie('dose_value'),
                   model_uri=SOMA.dose_value, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.respiratory_region = Slot(uri=DOSIMETRY.respiratory_region, name="respiratory_region", curie=DOSIMETRY.curie('respiratory_region'),
                   model_uri=SOMA.respiratory_region, domain=None, range=Optional[str])

slots.normalization_basis = Slot(uri=DOSIMETRY.normalization_basis, name="normalization_basis", curie=DOSIMETRY.curie('normalization_basis'),
                   model_uri=SOMA.normalization_basis, domain=None, range=Optional[str])

slots.dose_time_point = Slot(uri=DOSIMETRY.dose_time_point, name="dose_time_point", curie=DOSIMETRY.curie('dose_time_point'),
                   model_uri=SOMA.dose_time_point, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.exposure_generation_method = Slot(uri=DOSIMETRY.exposure_generation_method, name="exposure_generation_method", curie=DOSIMETRY.curie('exposure_generation_method'),
                   model_uri=SOMA.exposure_generation_method, domain=None, range=Optional[str])

slots.exposure_system_type = Slot(uri=DOSIMETRY.exposure_system_type, name="exposure_system_type", curie=DOSIMETRY.curie('exposure_system_type'),
                   model_uri=SOMA.exposure_system_type, domain=None, range=Optional[str])

slots.exposure_configuration = Slot(uri=DOSIMETRY.exposure_configuration, name="exposure_configuration", curie=DOSIMETRY.curie('exposure_configuration'),
                   model_uri=SOMA.exposure_configuration, domain=None, range=Optional[Union[str, "ExposureConfigurationEnum"]])

slots.concentration_metric = Slot(uri=DOSIMETRY.concentration_metric, name="concentration_metric", curie=DOSIMETRY.curie('concentration_metric'),
                   model_uri=SOMA.concentration_metric, domain=None, range=Optional[Union[str, "ConcentrationMetricEnum"]])

slots.concentration_measurement_method = Slot(uri=DOSIMETRY.concentration_measurement_method, name="concentration_measurement_method", curie=DOSIMETRY.curie('concentration_measurement_method'),
                   model_uri=SOMA.concentration_measurement_method, domain=None, range=Optional[Union[str, "ConcentrationMeasurementMethodEnum"]])

slots.concentration_measurement_location = Slot(uri=DOSIMETRY.concentration_measurement_location, name="concentration_measurement_location", curie=DOSIMETRY.curie('concentration_measurement_location'),
                   model_uri=SOMA.concentration_measurement_location, domain=None, range=Optional[str])

slots.breathing_zone_concentration = Slot(uri=DOSIMETRY.breathing_zone_concentration, name="breathing_zone_concentration", curie=DOSIMETRY.curie('breathing_zone_concentration'),
                   model_uri=SOMA.breathing_zone_concentration, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.mmad = Slot(uri=DOSIMETRY.mmad, name="mmad", curie=DOSIMETRY.curie('mmad'),
                   model_uri=SOMA.mmad, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.gsd = Slot(uri=DOSIMETRY.gsd, name="gsd", curie=DOSIMETRY.curie('gsd'),
                   model_uri=SOMA.gsd, domain=None, range=Optional[float])

slots.particle_density = Slot(uri=DOSIMETRY.particle_density, name="particle_density", curie=DOSIMETRY.curie('particle_density'),
                   model_uri=SOMA.particle_density, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.particle_hygroscopicity = Slot(uri=DOSIMETRY.particle_hygroscopicity, name="particle_hygroscopicity", curie=DOSIMETRY.curie('particle_hygroscopicity'),
                   model_uri=SOMA.particle_hygroscopicity, domain=None, range=Optional[str])

slots.sampling_frequency = Slot(uri=DOSIMETRY.sampling_frequency, name="sampling_frequency", curie=DOSIMETRY.curie('sampling_frequency'),
                   model_uri=SOMA.sampling_frequency, domain=None, range=Optional[str])

slots.sampling_duration = Slot(uri=DOSIMETRY.sampling_duration, name="sampling_duration", curie=DOSIMETRY.curie('sampling_duration'),
                   model_uri=SOMA.sampling_duration, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.sampling_efficiency = Slot(uri=DOSIMETRY.sampling_efficiency, name="sampling_efficiency", curie=DOSIMETRY.curie('sampling_efficiency'),
                   model_uri=SOMA.sampling_efficiency, domain=None, range=Optional[str])

slots.exposure_hours_per_day = Slot(uri=DOSIMETRY.exposure_hours_per_day, name="exposure_hours_per_day", curie=DOSIMETRY.curie('exposure_hours_per_day'),
                   model_uri=SOMA.exposure_hours_per_day, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.exposure_days_per_week = Slot(uri=DOSIMETRY.exposure_days_per_week, name="exposure_days_per_week", curie=DOSIMETRY.curie('exposure_days_per_week'),
                   model_uri=SOMA.exposure_days_per_week, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.exposure_total_duration = Slot(uri=DOSIMETRY.exposure_total_duration, name="exposure_total_duration", curie=DOSIMETRY.curie('exposure_total_duration'),
                   model_uri=SOMA.exposure_total_duration, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.post_exposure_period = Slot(uri=DOSIMETRY.post_exposure_period, name="post_exposure_period", curie=DOSIMETRY.curie('post_exposure_period'),
                   model_uri=SOMA.post_exposure_period, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.computational_models = Slot(uri=DOSIMETRY.computational_models, name="computational_models", curie=DOSIMETRY.curie('computational_models'),
                   model_uri=SOMA.computational_models, domain=None, range=Optional[Union[dict[Union[str, ComputationalModelId], Union[dict, ComputationalModel]], list[Union[dict, ComputationalModel]]]])

slots.model_executions = Slot(uri=DOSIMETRY.model_executions, name="model_executions", curie=DOSIMETRY.curie('model_executions'),
                   model_uri=SOMA.model_executions, domain=None, range=Optional[Union[dict[Union[str, ModelExecutionId], Union[dict, ModelExecution]], list[Union[dict, ModelExecution]]]])

slots.Unit_id = Slot(uri=AOP_FRAMEWORK.id, name="Unit_id", curie=AOP_FRAMEWORK.curie('id'),
                   model_uri=SOMA.Unit_id, domain=Unit, range=Union[str, UnitId],
                   pattern=re.compile(r'^(UO:\d{7}|UCUM:\S+|QUDT:\S+|STATO:\d{7})$'))

slots.CellTypeReference_id = Slot(uri=AOP_FRAMEWORK.id, name="CellTypeReference_id", curie=AOP_FRAMEWORK.curie('id'),
                   model_uri=SOMA.CellTypeReference_id, domain=CellTypeReference, range=Union[str, CellTypeReferenceId],
                   pattern=re.compile(r'^CL:\d{7}$'))

slots.SpeciesReference_id = Slot(uri=AOP_FRAMEWORK.id, name="SpeciesReference_id", curie=AOP_FRAMEWORK.curie('id'),
                   model_uri=SOMA.SpeciesReference_id, domain=SpeciesReference, range=Union[str, SpeciesReferenceId],
                   pattern=re.compile(r'^NCBITaxon:\d+$'))

slots.ChemicalEntityReference_id = Slot(uri=AOP_FRAMEWORK.id, name="ChemicalEntityReference_id", curie=AOP_FRAMEWORK.curie('id'),
                   model_uri=SOMA.ChemicalEntityReference_id, domain=ChemicalEntityReference, range=Union[str, ChemicalEntityReferenceId],
                   pattern=re.compile(r'^(CHEBI:\d+|ECTO:\d{7}|ENVO:\d{8})$'))

slots.AnatomicalEntityReference_id = Slot(uri=AOP_FRAMEWORK.id, name="AnatomicalEntityReference_id", curie=AOP_FRAMEWORK.curie('id'),
                   model_uri=SOMA.AnatomicalEntityReference_id, domain=AnatomicalEntityReference, range=Union[str, AnatomicalEntityReferenceId],
                   pattern=re.compile(r'^UBERON:\d{7}$'))

slots.CellLine_id = Slot(uri=AOP_FRAMEWORK.id, name="CellLine_id", curie=AOP_FRAMEWORK.curie('id'),
                   model_uri=SOMA.CellLine_id, domain=CellLine, range=Union[str, CellLineId],
                   pattern=re.compile(r'^CLO:\d{7}$'))

slots.CiliaryFunctionAssay_study_subject = Slot(uri=ASSAY_BASE.study_subject, name="CiliaryFunctionAssay_study_subject", curie=ASSAY_BASE.curie('study_subject'),
                   model_uri=SOMA.CiliaryFunctionAssay_study_subject, domain=CiliaryFunctionAssay, range=Optional[Union[dict, StudySubject]])

slots.CiliaryFunctionAssay_has_specified_output = Slot(uri=ASSAY_BASE.has_specified_output, name="CiliaryFunctionAssay_has_specified_output", curie=ASSAY_BASE.curie('has_specified_output'),
                   model_uri=SOMA.CiliaryFunctionAssay_has_specified_output, domain=CiliaryFunctionAssay, range=Optional[Union[dict[Union[str, CiliaryFunctionOutputId], Union[dict, "CiliaryFunctionOutput"]], list[Union[dict, "CiliaryFunctionOutput"]]]])

slots.ASLAssay_has_specified_output = Slot(uri=ASSAY_BASE.has_specified_output, name="ASLAssay_has_specified_output", curie=ASSAY_BASE.curie('has_specified_output'),
                   model_uri=SOMA.ASLAssay_has_specified_output, domain=ASLAssay, range=Optional[Union[dict[Union[str, ASLOutputId], Union[dict, "ASLOutput"]], list[Union[dict, "ASLOutput"]]]])

slots.MucociliaryClearanceAssay_has_specified_output = Slot(uri=ASSAY_BASE.has_specified_output, name="MucociliaryClearanceAssay_has_specified_output", curie=ASSAY_BASE.curie('has_specified_output'),
                   model_uri=SOMA.MucociliaryClearanceAssay_has_specified_output, domain=MucociliaryClearanceAssay, range=Optional[Union[dict[Union[str, MucociliaryClearanceOutputId], Union[dict, "MucociliaryClearanceOutput"]], list[Union[dict, "MucociliaryClearanceOutput"]]]])

slots.OxidativeStressAssay_has_specified_output = Slot(uri=ASSAY_BASE.has_specified_output, name="OxidativeStressAssay_has_specified_output", curie=ASSAY_BASE.curie('has_specified_output'),
                   model_uri=SOMA.OxidativeStressAssay_has_specified_output, domain=OxidativeStressAssay, range=Optional[Union[dict[Union[str, OxidativeStressOutputId], Union[dict, "OxidativeStressOutput"]], list[Union[dict, "OxidativeStressOutput"]]]])

slots.CFTRFunctionAssay_has_specified_output = Slot(uri=ASSAY_BASE.has_specified_output, name="CFTRFunctionAssay_has_specified_output", curie=ASSAY_BASE.curie('has_specified_output'),
                   model_uri=SOMA.CFTRFunctionAssay_has_specified_output, domain=CFTRFunctionAssay, range=Optional[Union[dict[Union[str, CFTRFunctionOutputId], Union[dict, "CFTRFunctionOutput"]], list[Union[dict, "CFTRFunctionOutput"]]]])

slots.EGFRSignalingAssay_has_specified_output = Slot(uri=ASSAY_BASE.has_specified_output, name="EGFRSignalingAssay_has_specified_output", curie=ASSAY_BASE.curie('has_specified_output'),
                   model_uri=SOMA.EGFRSignalingAssay_has_specified_output, domain=EGFRSignalingAssay, range=Optional[Union[dict[Union[str, EGFRSignalingOutputId], Union[dict, "EGFRSignalingOutput"]], list[Union[dict, "EGFRSignalingOutput"]]]])

slots.GobletCellAssay_has_specified_output = Slot(uri=ASSAY_BASE.has_specified_output, name="GobletCellAssay_has_specified_output", curie=ASSAY_BASE.curie('has_specified_output'),
                   model_uri=SOMA.GobletCellAssay_has_specified_output, domain=GobletCellAssay, range=Optional[Union[dict[Union[str, GobletCellOutputId], Union[dict, "GobletCellOutput"]], list[Union[dict, "GobletCellOutput"]]]])

slots.BALFSputumAssay_study_subject = Slot(uri=ASSAY_BASE.study_subject, name="BALFSputumAssay_study_subject", curie=ASSAY_BASE.curie('study_subject'),
                   model_uri=SOMA.BALFSputumAssay_study_subject, domain=BALFSputumAssay, range=Optional[Union[dict, InVivoSubject]])

slots.BALFSputumAssay_has_specified_output = Slot(uri=ASSAY_BASE.has_specified_output, name="BALFSputumAssay_has_specified_output", curie=ASSAY_BASE.curie('has_specified_output'),
                   model_uri=SOMA.BALFSputumAssay_has_specified_output, domain=BALFSputumAssay, range=Optional[Union[dict[Union[str, BALFSputumOutputId], Union[dict, "BALFSputumOutput"]], list[Union[dict, "BALFSputumOutput"]]]])

slots.LungFunctionAssay_study_subject = Slot(uri=ASSAY_BASE.study_subject, name="LungFunctionAssay_study_subject", curie=ASSAY_BASE.curie('study_subject'),
                   model_uri=SOMA.LungFunctionAssay_study_subject, domain=LungFunctionAssay, range=Optional[Union[dict, InVivoSubject]])

slots.LungFunctionAssay_has_specified_output = Slot(uri=ASSAY_BASE.has_specified_output, name="LungFunctionAssay_has_specified_output", curie=ASSAY_BASE.curie('has_specified_output'),
                   model_uri=SOMA.LungFunctionAssay_has_specified_output, domain=LungFunctionAssay, range=Optional[Union[dict[Union[str, LungFunctionOutputId], Union[dict, "LungFunctionOutput"]], list[Union[dict, "LungFunctionOutput"]]]])

slots.FoxJExpressionAssay_has_specified_output = Slot(uri=ASSAY_BASE.has_specified_output, name="FoxJExpressionAssay_has_specified_output", curie=ASSAY_BASE.curie('has_specified_output'),
                   model_uri=SOMA.FoxJExpressionAssay_has_specified_output, domain=FoxJExpressionAssay, range=Optional[Union[dict[Union[str, FoxJExpressionOutputId], Union[dict, "FoxJExpressionOutput"]], list[Union[dict, "FoxJExpressionOutput"]]]])

slots.GeneExpressionAssay_has_specified_output = Slot(uri=ASSAY_BASE.has_specified_output, name="GeneExpressionAssay_has_specified_output", curie=ASSAY_BASE.curie('has_specified_output'),
                   model_uri=SOMA.GeneExpressionAssay_has_specified_output, domain=GeneExpressionAssay, range=Optional[Union[dict[Union[str, GeneExpressionOutputId], Union[dict, "GeneExpressionOutput"]], list[Union[dict, "GeneExpressionOutput"]]]])
