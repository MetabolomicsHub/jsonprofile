from jsonprofile.profile.constraints import (
    CollectionConstraint,
)
from jsonprofile.profile.model import (
    FieldRequirement,
    FieldRequirementGroup,
    JsonProfile,
)

MTD_SMF_PROFILE = JsonProfile(
    id="https://github.com/HUPO-PSI/mzTab-M/tree/main/schema/profiles/mztabm-mtd_smf-profile-2.1.0-M.json",
    extends="https://github.com/HUPO-PSI/mzTab-M/tree/main/schema/profiles/mztabm-default-profile-2.1.0-M.json",
    version="2.1.0-M",
    name="mzTab-M 2.1.0-M File Profile with feature section",
    description="mzTab-M Default Profile  with metadata and feature section",
    requirements={
        "$": FieldRequirementGroup(
            requirements=[
                FieldRequirement(
                    code="MTD_SML-0001",
                    enforcement_level="required",
                    required_properties=["metadata", "smallMoleculeFeature"],
                ),
            ]
        ),
        "$.smallMoleculeSummary": FieldRequirement(
            code="D-SML-0001",
            enforcement_level="recommended",
            match_is_required=True,
            value_constraint=CollectionConstraint(min_occurs=1),
        ),
        "$.smallMoleculeSummary[*]": FieldRequirement(
            code="D-SML-0010",
            required_properties=[
                "prefix",
                "header_prefix",
                "sml_id",
                "smf_id_refs",
                "database_identifier",
                "chemical_formula",
                "smiles",
                "inchi",
                "chemical_name",
                "uri",
                "theoretical_neutral_mass",
                "adduct_ions",
                "reliability",
                "best_id_confidence_measure",
                "best_id_confidence_value",
            ],
        ),
        "$.smallMoleculeSummary[*].prefix": None,
        "$.smallMoleculeSummary[*].header_prefix": None,
        "$.smallMoleculeSummary[*].sml_id": None,
        "$.smallMoleculeSummary[*].smf_id_refs[*]": None,
        "$.smallMoleculeSummary[*].database_identifier[*]": None,
        "$.smallMoleculeSummary[*].chemical_formula[*]": None,
        "$.smallMoleculeSummary[*].smiles[*]": None,
        "$.smallMoleculeSummary[*].inchi[*]": None,
        "$.smallMoleculeSummary[*].chemical_name[*]": None,
        "$.smallMoleculeSummary[*].uri[*]": None,
        "$.smallMoleculeSummary[*].theoretical_neutral_mass[*]": None,
        "$.smallMoleculeSummary[*].adduct_ions[*]": None,
        "$.smallMoleculeSummary[*].best_id_confidence_measure": None,
        "$.smallMoleculeSummary[*].best_id_confidence_value": None,
        "$.smallMoleculeSummary[*].abundance_assay[*]": None,
        "$.smallMoleculeSummary[*].abundance_study_variable[*]": None,
        "$.smallMoleculeSummary[*].abundance_variation_study_variable[*]": None,
        "$.smallMoleculeSummary[*].opt[*]": None,
        "$.smallMoleculeFeature": FieldRequirement(
            code="MTD_SML-SMF-0001",
            enforcement_level="required",
            match_is_required=True,
        ),
        "$.smallMoleculeEvidence": FieldRequirement(
            code="D-MTD_SML-0001",
            enforcement_level="optional",
            match_is_required=False,
        ),
    },
)
