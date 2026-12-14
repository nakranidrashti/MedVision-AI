# MedVision AI — Week 01 Final Dataset Audit

**Project:** AI-Based Medical Image Analysis & Clinical Report Generation System  
**Dataset:** IU X-Ray (Indiana University Chest X-Ray)  
**Selected modality:** Chest radiographs  
**Audit status:** Structurally validated

## 1. Dataset Overview

| Metric | Result |
|---|---:|
| Total PNG images | 7,470 |
| Total XML reports | 3,955 |
| Unique report identifiers (`uId`) | 3,955 |
| Unique IU X-Ray identifiers (`IUXRId`) | 3,955 |
| Unique image references | 7,470 |
| Duplicate image references | 0 |

## 2. Image–Report Pairing Audit

- Total image references: 7,470
- Matched image references: 7,470
- Missing image references: 0
- Reports without image references: 104
- Orphan image files: 0

All 7,470 referenced images were successfully matched to their corresponding XML reports.

## 3. Clinical Report Availability

| Report section | Available reports | Missing reports |
|---|---:|---:|
| Findings | 3,425 | 530 |
| Impression | 3,921 | 34 |
| Indication | 3,865 | 90 |

- Reports containing both Findings and Impression: 3,419.
- These records are candidate examples for further training-data selection, not a final approved training set.

## 4. Metadata and Identifier Audit

- `uId`: retained as the source report/document identifier.
- `IUXRId`: retained as the original IU X-Ray identifier.
- `pmcId`: retained as source metadata where available.
- `imgModality`: raw value `7` found in all 7,470 image references.

**Limitation:** The inspected XML fields do not establish a verified patient-level identifier or formally confirmed study-ID field. Therefore, patient IDs and study IDs have not been fabricated or inferred.

## 5. MeSH Finding Label Audit

- Reports containing MeSH labels: 3,955.
- Unique MeSH terms: 1,717.
- Total annotations: 8,298.
- Terms appearing in five or fewer reports: 1,516 (88.3%).

The label distribution is highly imbalanced. MeSH terms are indexing metadata and should not automatically be treated as ground-truth disease labels. Clinical label curation and normalization are required before classification training.

## 6. Image Caption and Projection Audit

Captions frequently describe combined frontal and lateral chest examinations.

However, captions do not reliably identify the projection of each individual PNG image. Therefore, no definitive image-level PA/AP/Lateral labels have been assigned.

## 7. Structural Manifest Validation

| Validation check | Result |
|---|---|
| Image row count | PASS |
| Report row count | PASS |
| Duplicate image IDs | PASS |
| Missing image files | PASS |
| Unmatched reports | PASS |
| Image-count consistency | PASS |

**Final result:** All six structural validation checks passed.

## 8. Dataset Limitations

1. Some reports lack Findings or Impression sections.
2. Verified patient-level identifiers were not established in the inspected metadata.
3. Individual image projection labels cannot reliably be derived from captions.
4. MeSH labels require clinical curation due to long-tail distribution and class imbalance.
5. Structural validation does not establish clinical accuracy or model-training readiness.

## 9. Licensing Consideration

The inspected XML metadata indicates Creative Commons BY-NC-ND 4.0 licensing. Non-commercial and no-derivatives restrictions must be considered. Review the applicable license terms before redistribution, publication, model distribution, or commercial deployment.

## 10. Week 01 Conclusion

The IU X-Ray dataset was selected for the MedVision AI project because it contains paired chest radiograph images and existing radiology reports.

The image-report manifest was created, metadata and report availability were audited, and all six structural validation checks passed.

**Week 01 deliverables:**
- Image manifest
- Report manifest
- Metadata audit
- Report parser
- Manifest validator
- MeSH label frequency audit
- Dataset overview notebook
- Final dataset audit report

**Next phase:** Prepare the curated image-report dataset for exploratory analysis and model development.