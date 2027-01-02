# Phase 4 — research consolidation and proposed hardware design
Objective: document explicitly human-approved bounded phase-4 closure (L8); preserve approved code/tests/environment, no technical-review repetition, phase 5, commits or push. Earlier no-closure limits are historical.
Baseline: main 8ffc1469281eccb714e6dae83d153d83d0edd88b. No commits/push. Checks: documentation consistency, affected links, protected-file hashes, Git; no tests/hardware execution.

## Specs
- S1: “Documentar dentro del repositorio las seis implementaciones profesionales auditadas, sus revisiones inmutables, fuentes, estrategias, ventajas, limitaciones, licencias y prácticas aplicables.” “Preservar las limitaciones metodológicas y no presentar las pruebas de terceros como validaciones de See-You.”
- S2: “CPU como dispositivo predeterminado.” “Solicitudes explícitas cpu, mps, cuda y cuda:N.” “Interpretar cuda sin índice como GPU lógica 0.” “Validar índices contra los dispositivos visibles para PyTorch.” “Resolver un único dispositivo por ejecución.”
- S3: “No incorporar selección automática ni entrenamiento distribuido.” “Rechazar dispositivos inválidos o indisponibles mediante errores explícitos.” “No realizar fallback silencioso.” “No modificar automáticamente precisión, threads, visibilidad CUDA ni variables globales de fallback.”
- S4: “Detectar y proponer una política explícita para PYTORCH_ENABLE_MPS_FALLBACK heredada del entorno.” “Mantener separadas la detección, selección, colocación y validación de ejecución.” “Distinguir los efectos secundarios inherentes a las consultas de PyTorch de los cambios de configuración realizados por nuestra propia implementación.”
- S5: “Justificar si bastan funciones pequeñas y tipos existentes de PyTorch.” “No introducir clases abstractas, registros, plugins o patrones de diseño sin necesidad demostrada.”
- S6: “Preparar una matriz de casos de prueba” “Comprobaciones mediante mocks independientes del hardware.” “Distinguir las pruebas unitarias de la validación sobre hardware real.” “Reservar las operaciones tensoriales, autograd y optimización para la fase 5.”
- S7: “Actualizar primero el diseño y los criterios de aceptación según estas decisiones.” “Si no aparecen contradicciones materiales con los ADR, requisitos o estándares aprobados, queda autorizada la implementación de la fase 4.”
- S8: “No modificar el entorno aprobado, las dependencias, el lockfile, los ADR, los requisitos ni los estándares.” “No iniciar la fase 5 ni ejecutar E00.” “No cerrar formalmente la fase 4 ni realizar commit o push sin mi aprobación expresa.”
- S9: “Exponer la interfaz pública desde `see_you.hardware`” “Conservar la implementación interna en `device.py`.” “No crear módulos vacíos, jerarquías de aceleradores, clases abstractas, plugins ni infraestructura especulativa.”
- S10: “Aceptar índices decimales ASCII no negativos en representación canónica, sin ceros iniciales excepto `0`.” “No corregir entradas inválidas silenciosamente.”
- S11: “Aplicar RED/GREEN y pruebas de regresión.” “Preservación de los siete tests existentes de la fase 3.” “Utilizar mocks para los escenarios independientes del hardware. No presentar sus resultados como validación efectiva de aceleradores.”
- S12: “Revisión técnica independiente.” “Explicación pedagógica del código.” “No declarar soporte efectivo de aceleradores basándose únicamente en su detección.”

- S13: “Autorizo expresamente el cierre de la fase 4.” “Aclarar documentalmente que esta política también rechaza valores desconocidos y que no demuestra el estado efectivo capturado por PyTorch.” “Conservar como mejora menor pendiente la precisión del mensaje de error. No modificar el código ni los tests aprobados durante este cierre.”

## Tasks
- T1 [S1] completed — docs/research/hardware-abstraction-audit.md consolidates six pinned audits/eleven dimensions;50references+local links checked. No freshinvestigation/execution/technicalchanges. No commit permitted.
- T2 [S2-S10] completed — approved design/acceptance updated before source; subpackage/publicexport, canonicalASCIIindices(noleadingzeros), strictobservedMPSflag andbuiltinerrors. No material contradiction observed with ADRs0001–0004/14requirements/41standards/approvedenvironment; conditionalimplementationgate satisfied. Doclinks9targets0errors/diffcheck0. No commit permitted.
- T3 [S1-S8] completed — parent documentary readback: minimaldiagnostictransport and load-time-test claims clarified; originalNeMoURLs restored and detection-loopcoverage bounded. Six-doccheck38localtargets/2fragments/51references0errors, siximmutablepins/14requirementrows present;13protectedSHA256unchanged;diffchecks0/HEAD8ffc146unchanged. Nativeassessunavailable dueuntrackeddeclaration, no separateverifier routed; native review applicability unknown. No tests/code/deps/commit/push. Finaldesignremainsproposal awaitinghumanapproval.

- T4 [S2-S11] completed — publicpackage resolver withcanonicalgrammar/strictMPSflag/no otherbackendqueries; REDimport/23grammarfail/36backendfail then GREEN75hardwarecases; original7pass; full82pass3.76s. Evidence hardware-abstraction-validation.md; protectedphase3hashesunchanged. Risk item5. No commit.
- T5 [S8-S12] completed — independent isolatedcandidate82pass3.81s/baseline7pass2.75s/15scratchcontractprobespass0.89s;35protectedtrackedfiles unchanged, no blockers. Parent82pass4.05s; no realacceleratorqueries/execution. Nativeoutsideview follows finaldocs. Humanreviewpending.
- T6 [S1-S12] completed — evidence/14RF-RNF/41ESaudit/pedagogicalexplanation consolidated. Parent82pass4.05s, independent82pass3.81s+baseline7+15scratchprobes;13protectedhashes unchanged. Native review-e8c54761b228a3d4 approved/acknowledged after rejectedmalformedpath and exactreofferedslots; advisoryR2-001 oldresearchproposalwording retainedlaterwork, no correction/rerun. Humanreviewpending/no phaseclosure/commit/push.

- T7 [S13] completed — seven currentdocs aligned to explicitL8boundedphase4closure; unknownpresentnon0MPSvalues rejectedconservatively, effectiveloadtimestateunknown, diagnosticwordingminorOPEN; researchproposalstaleR2-001resolvedhistorically. No technical edits/review repetition.
- T8 [S13] completed — parent seven-doc63links/6fragments0errors;21protectedSHA256unchanged;gitdiffcheck0, indexempty/HEAD8ffc146unchanged. Auxiliarynoindexexit1denotesnewfilediffs/no whitespaceoutput, notsourcefailure. Closure/checkpointEngram/exact12proposedpaths recorded; no commit/push/phase5.

## Log
### L1 — Original request (verbatim)
# See-You — Fase 4: Consolidación de investigación y diseño de abstracción de hardware

Apruebo los resultados de la investigación técnica registrada en Engram #6200 y el checkpoint #6201.

Autorizo avanzar con la consolidación documental de la investigación y el diseño de la abstracción de hardware, sin implementar código todavía.

## 1. Consolidar la investigación

Documentar dentro del repositorio las seis implementaciones profesionales auditadas, sus revisiones inmutables, fuentes, estrategias, ventajas, limitaciones, licencias y prácticas aplicables.

Preservar las limitaciones metodológicas y no presentar las pruebas de terceros como validaciones de See-You.

## 2. Elaborar el diseño

Evaluar las siguientes decisiones propuestas:

- Utilizar exclusivamente PyTorch y la biblioteca estándar de Python.
- CPU como dispositivo predeterminado.
- Solicitudes explícitas cpu, mps, cuda y cuda:N.
- Interpretar cuda sin índice como GPU lógica 0.
- Validar índices contra los dispositivos visibles para PyTorch.
- Resolver un único dispositivo por ejecución.
- No incorporar selección automática ni entrenamiento distribuido.
- Rechazar dispositivos inválidos o indisponibles mediante errores explícitos.
- No realizar fallback silencioso.
- No modificar automáticamente precisión, threads, visibilidad CUDA ni variables globales de fallback.
- Detectar y proponer una política explícita para PYTORCH_ENABLE_MPS_FALLBACK heredada del entorno.
- Mantener separadas la detección, selección, colocación y validación de ejecución.

Contrastar estas decisiones con los requisitos aprobados, ADR, diseño del entorno y Engineering Standards v1.0.

Presentar cualquier conflicto o alternativa antes de adoptar una decisión definitiva.

## 3. Contrato del componente

Proponer:

- Ubicación dentro de la estructura existente.
- Responsabilidades.
- Interfaz pública mínima.
- Tipos de entrada y salida.
- Representación del dispositivo resuelto.
- Errores esperados.
- Información de diagnóstico.
- Comportamiento ante distintas configuraciones de hardware.
- Integración futura con el código de entrenamiento.

Justificar si bastan funciones pequeñas y tipos existentes de PyTorch.

No introducir clases abstractas, registros, plugins o patrones de diseño sin necesidad demostrada.

Distinguir los efectos secundarios inherentes a las consultas de PyTorch de los cambios de configuración realizados por nuestra propia implementación.

## 4. Diseño de pruebas

Preparar una matriz de casos de prueba que contemple:

- CPU predeterminada.
- CPU explícita.
- MPS disponible y no disponible.
- CUDA disponible y no disponible.
- Índices CUDA válidos e inválidos.
- Dispositivos desconocidos.
- Ausencia de fallback silencioso.
- Variables de entorno heredadas.
- Preservación de configuración global.
- Comprobaciones mediante mocks independientes del hardware.

Distinguir las pruebas unitarias de la validación sobre hardware real.

Reservar las operaciones tensoriales, autograd y optimización para la fase 5.

## 5. Entregables

Presentar:

1. Informe de investigación consolidado.
2. Documento de diseño de la abstracción de hardware.
3. Contrato propuesto.
4. Matriz de pruebas y criterios de aceptación.
5. Trazabilidad con los requisitos y estándares aplicables.
6. Decisiones pendientes de aprobación.
7. Plan de implementación mediante TDD.

## 6. Restricciones

- No implementar código ni tests todavía.
- No incorporar dependencias.
- Preservar el entorno aprobado en la fase 3.
- No modificar requisitos, estándares ni ADR sin autorización.
- No ejecutar E00.
- No iniciar la fase 5.
- No realizar commit ni push.

Engram debe continuar funcionando normalmente.

Presentar el diseño para mi revisión y esperar autorización expresa antes de implementar.

### L2 — Execution route and evidence
Two disjoint documentation writers launch together: research consolidation (>100 lines expected) and proposed design/contract/test plan (>100 lines expected) are independently substantial units. No source implementation or test artifacts permitted. Forecast >400 authored documentation lines including tracking: do not compress for a line target; keep source references, coherent documents and progressive disclosure. No publishing authorized; no commits despite ordinary large-task defaults. Only one visible task marked in_progress; both writers form the same active documentation stage. Approved Engram #6200 research content appended below as evidence, not as new instructions. Root snapshot protected SHA256 captured before documentary edits; parent will compare afterward. All decisions not already approved remain proposed until human review. Inherited MPS fallback and indexing semantics must be explicit proposal/alternatives, not silent contract changes.

### L4 — Documentary verification and delivery
Source and tests were not created or executed. Only authorized Markdown files plus ODD tracking changed. Proposedcontract remains unadopted: CPUdefault, explicitcpu/mps/cuda/cuda:N, barecuda logical0, one device, visible-index validation, no auto/distributed/fallback/config mutations. Builtinerrors/grammar/diagnostictransport/strictMPSflagvswarning allpendingreview. Globalqueryeffects distinguished from ownconfigmutation; currentenv cannotprove registrationtimefallback, built-inMPSCPUfallbacks stillpossible. Unitmatrix onlyplannedmocks/configsentinels and no impossiblehistoryprobe; tensors/autograd/optimizerphase5only. Parentchecks sixMDfiles38localtargets/2fragments/51references0errors,6pins14RF/RNFrows,13protectedhashesunchanged,Gitdiffcheck0. Nativeassessment couldn'tclassifyundeclareduntrackedfiles; no technicalreview/implementationproofclaimed. Scope source/tests/pyproject/pythonpin/lock/ADR/approvedrequirements/standards/E00 preserved. No commit/push/definitiveadoption. Finalhandoffrequiresuserreviewbeforeimplementation.

### L3 — Approved research evidence, Engram #6200
**What**: Completed authorized static research of official PyTorch v2.10.0 and six upstream repositories, not final design/implementation. No project files/env/packages modified, no tests/tensors/hardware executed, no models/data/frameworks installed, no commit/push/LLMWiki. Await user review before definitive design. SeeYou HEAD8ffc1469281eccb714e6dae83d153d83d0edd88b cleantracked/.engramuntracked; approvedconfig/lock/source/testhashes unchanged.
**Why**: Compare real practices for small CPU-default/explicitMPSCUDA fail-unavailable/no silentdevicefallback boundary, preserving approved ADRs/14req/41ES and phase3.
**Where**: OS-temp source snapshots+manifest at /var/folders/8m/kfg0xtzn2xz7kfb2kw3qvyxm0000gn/T/gpKiXjhL/see-you-hardware-sources-66ffs18e . Read-onlygitlsremote and exactSHA rawfiles, Atommaintenance. RESTAPIratelimited, alternateHTML/Git/rawworked; one verifierquotafailure recovered after explicit humanrestoredquota confirmation. Read-onlyverifiers analyzedlocalcaptures. Pins: visionv0.25.0=8ac84ee75afb1c327902156b5336f56ad63b7e2f; reasoning=17f2add470e11508ade0845d4397009bc1aa298d; Lightning2.6.6=771017e4f39b314b49abd4a1d65905c74268d248; Acceleratev1.16.0=f938aab2a89a8822101937446057211b8059527b (annotatedtagad820d17486364df7dabdec98b6f7e84e1ebec29); Ultralytics=d0603381f5bfb8bf94dbf1321dfcba946c20d09c; NeMo=9cb0cb0296fce52fc8662bed23b20ffa6827b94a. Permalink form github.com/OWNER/REPO/blob/SHA/PATH#Lline. Capturedactivityvision2026-11-20mainHEAD4174d08e42fb04453a373a1208bb086913347adf;reasoning2026-12-28;LightningmasterHEAD8baa3ab474b101e7eb682e0e6e3876fc050d7aa9 updated2026-12-28(stalemain2024notinactivity);Acceleratemain290d8eb3d25c225a8466983a12109c4bb12028fb updated2026-12-31;Ultralytics2027-01-01;NeMo2026-12-31. Recentcommits≠supportguarantee; archivalflagsnotindependentlyestablished.
**Learned — official PyTorch**: torch.device is descriptor nothardwarevalidation; MPSis_built≠is_available, CUDAlazyinit mayfail later. torch.accelerator.current_accelerator defaultcompiletime/forksafe; availabilityprobe usuallyruntimeaffectsfork. MPSFallback.mm v2.10.0 reads env atregistration; PYTORCH_ENABLE_MPS_FALLBACK requestsCPUunsupportedoperatorfallback, warningperformance/copies, notwholesalemodelCPUdevicechange. Some explicitfallbackregistrations(embedding_renorm_,linalg_svd variants) exist evenwithoutflag: cannotpromiseallMPSopsnative merelyflagoff. No runtimevalidation done.
**Vision**: references/{classification,detection,segmentation,video_classification}/train.py default--devicecuda, constructdevice then model/data .to. No ownavailability/error/fallbackcontract; baddevice maybemaskedbydatasetload; CLI/distributed/outputdirsideeffects beforefinalplacement. test/test_models.py cpu_and_cuda/forward/backward/autocast/skips; noMPScases in inspectedfile; no selectionmocksfoundthere. setup.py nativebuildavailability≠runtimeselection. BSD3license. Versionv0.25READMEtableonlythroughTorch2.9/vision0.24, so doNOTclaimverified2.10mapping/runtimecompatibility; setupconstraintsenvcontrolled. Borrow explicitpropagation, notnativeextensions/datasetpipeline.
**Reasoning**: ch02.py10–39 get_device CUDA>MPS>XPU>CPU, selectorprints andmutatesTF32globalprecision. ch03.py52–145 loading/downloading/checkpointtorch.loadwithoutmap_location/.to/compile mixed; callerexplicitdeviceparam accepted. ch02.generate_stats checksactualoutputdevice butqueriesbackendmemory potentiallydifferent; MPSmemoryunreported. tests/test_ch02.py19–154 deviceassertCPU/CUDA/MPSomitsimplementedXPU;TF32testmocksCUDAandTorch2.9–2.10gate,noGPUkernel/compileexecuted;dummymodelgeneration. pyprojectTorch>=2.10,<3 supportsadmissibilityonly; notebooks/tokenizer/vizdepsnotneededbySeeYou. Apache2.
**Lightning**: accelerator_connector74–532 separatesflags,accelerator,cluster,strategy,precision; autoTPU>MPS>CUDA>CPU, gpuMPS>CUDA; explicitunavailablethrowsMisconfigurationException. fabricacceleratorsCPU/CUDA/MPS implementcommoninterfaces/registry/injection;CUDAsetupset_device, find_usable_cuda_devices tensorallocation/racewarning; parserrejectsduplicates/invalidlogicalids. CPU16mixed adaptsbf16warning;MPSDDPrejected. Actualtests mockedabsence/autopriority and nativegates in tests/tests_pytorch/trainer/connectors/test_accelerator_connector.py259–920;tests/tests_fabric/accelerators/test_{cuda,mps}.py. requirements/pytorch/base.txt declares torch>=2.1,<2.10, comment upperboundsremovedoninstallunlessstrict; packagingbodynotaudited=>doNOTclaimcompatibility/incompatibilityresolved. Apache2; registries/poly/injectionobservednotblanketSOLID.
**Accelerate**: state.py PartialStateBorg/sharedstate process/deviceenvpolicy; CPUforce, envdevicecanstoreunusableindex, placementlaterAccelerator.prepare_model accelerator.py1737–1853. defaultdevice calls utils/imports.py get_torch_accelerator_backend: parentfetchedexactpinnedhelper, delegates torch.accelerator.current_accelerator then backend-specificchecks(CUDANVML/MPSbuilt+available),notassumedoldhardcodedpriority. defaultMPSsetsPYTORCH_ENABLE_MPS_FALLBACK=1;effectcoverage/timingnotruntimeverified. operations.send_to_device retrywithoutnonblocking isargumentcompatibilitynotdevicefallback. State reprreportsresolvedbackend/processdevice; tests_accelerator envdevice64mockonlydescriptor, resets, cpu preparation;utils nestedtransfer assertions. Python>=3.11/Torch>=2.6metadata admits2.10 nottested. Apache2. No framework/sharedstate/autofallbackadoptionrecommended.
**Ultralytics**: torch_utils.select_device179–360 emptydefaultcurrentCUDAelseCPU,explicitunavailableMPSfallsCPU; CUDAinvalidValueError, logicalvisibleindices; -1idleGPUselection; some torch.device/nonCPUbackendsbypasschecks. Doesn'tmutateCUDA_VISIBLE_DEVICES in auditedrevision; maysetcurrentdevice/threads/platformbackendsettings. autocast118–161 MPSoldTorchprecisiondisable≠tensormigration. trainer158–204/287–428 parse/select/backend/model.to/precision/train,DDPrankpath. tests/test_python.py177–236 test_select_device mocksGPUcounts/setter/visibilitynonmutation/currentdevice/indexmapping;test_cuda.py GPUgates/integrationtrain(noexecutionbyus). args.yaml canretainmpsafterCPUfallback;selectedlog≠effectiveplacement. Python>=3.8/Torch>=1.8constraintaloneallows2.10;includesvision/OpenCVetc unnecessary. AGPL3sourceLICENSE;networkmodifiedversion/sourceofferconditional§13,commercialusenotblanketforbidden; noenterpriseexceptionassessed.
**NeMo**: currentREADME9–72 isNeMoSpeech3.1.0 after2.7.3split; don'tattributeoldMegatronpaths404tocurrenttree. ModelPT29–156 imports lightning.pytorch.LightningModule/Trainer, frameworkinheritance+concreteTrainer, config/checkpointconnector/AppStateSingletonrankCUDAmetadata; runtimepolicydelegatedLightning notownthreebackendresolver. exp_manager804–825 recordsargv/gitsha/diff/logs/filesrank0; notcompleteselected/effective/hardwaretraceproof. tests/core/test_lightning_checkpoint_compatibility.py28–136 CPUTrainer,checkpointpolicy/S3mapmock;test_dependency_compatibility namespaces/lazyimports/telemetry;test_exp_manager CPU/config/log/resume;conftest56–166 GPUdefaulttestmode explicit--cpu/markers/skips/opt-inmodeldownloads. Noexecution. Python>=3.12/Torch>=2.7minimum,Lightningextras>=2.6.6,<2.7 plusHydra/OmegaConf; CUDAextrasspecificnewerTorch and READMECUDAtraininggoal =>notMPScertificationor2.10tested. Apache2, models/assetsseparatelicenses.
**Recommendation not adopted design**: preserveCPUdefault explicitacceleratorerrors, no automaticpriority or hiddenoperatorfallback/precision/thread/envmutation; smallfunctionalboundaries and deviceparameterpassing, no frameworks/registry/plugin/distributedstackabsentneed. Separateavailability/requested/resolved/placement/workloadvalidation and logfallbackstatus/version/index/unknowns; unitmockabsence≠hardwareproof. Lateractualworkloadvalidationbelongsphases5–6, notcurrentresearch. Open questions for user beforedesign: CUDAindexscope/visibility and logicaldevice, selectionentrypoint, diagnosticdetail/metadata minimum, inheritedMPSfallbackenvpolicy and unavoidablebuiltinfallbackdisclosure, pureselectionvsseparatefutureprobe, configurableprobesfortests (notnewdependency). No need reopenapprovedCPU/no-silentfallbackpolicy;auto wouldrequireexplicitnewapproval. Localstudy/generalideas≠copyinglicensedcode; BSD/Apache notices/NOTICEpatentmodificationterms and AGPLconditions applyactualreuse; nolegalassurance.

### L5 — Approved contract and conditional implementation authorization (verbatim)
# See-You — Fase 4: Aprobación del contrato e implementación

Apruebo la investigación y el diseño de abstracción de hardware, con las siguientes precisiones arquitectónicas y contractuales.

## 1. Criterio industrial

See-You debe demostrar capacidad técnica industrial en ingeniería de software e inteligencia artificial.

Adoptaremos como referencias principales de organización de infraestructura a PyTorch y PyTorch Lightning, conservando la simplicidad de Sebastian Raschka y las prácticas aplicables de NVIDIA, Hugging Face y Ultralytics.

No reproduciremos arquitecturas complejas sin una necesidad concreta.

## 2. Organización del componente

Sustituir el módulo individual propuesto por un subpaquete especializado:

```text
src/see_you/
    __init__.py
    hardware/
        __init__.py
        device.py
```

Exponer la interfaz pública desde `see_you.hardware`:

```python
from see_you.hardware import resolve_device
```

Conservar la implementación interna en `device.py`.

No crear módulos vacíos, jerarquías de aceleradores, clases abstractas, plugins ni infraestructura especulativa.

Documentar la justificación de esta organización con referencias a PyTorch, Lightning y ADR 0001.

## 3. Contrato aprobado

```python
resolve_device(request: str | None = None) -> torch.device
```

- `None` y `cpu`: CPU.
- `mps`: MPS explícito.
- `cuda`: equivalente a `cuda:0`.
- `cuda:N`: dispositivo CUDA con índice lógico válido.

Aceptar índices decimales ASCII no negativos en representación canónica, sin ceros iniciales excepto `0`.

Rechazar formatos alternativos, cadenas vacías, espacios, mayúsculas, índices negativos y dispositivos ajenos al alcance.

No corregir entradas inválidas silenciosamente.

## 4. Excepciones

- `TypeError`: tipo de argumento inválido.
- `ValueError`: solicitud sintácticamente inválida o índice fuera del rango visible.
- `RuntimeError`: backend solicitado no disponible o configuración de ejecución incompatible.

Proporcionar diagnósticos claros y pertinentes, sin crear una jerarquía personalizada de excepciones por ahora.

## 5. Política de hardware

- CPU predeterminada.
- Consultar únicamente el backend solicitado.
- No realizar selección automática.
- No realizar fallback silencioso.
- No modificar precisión, threads, visibilidad CUDA ni otras configuraciones globales.
- No activar ni modificar PYTORCH_ENABLE_MPS_FALLBACK.
- Rechazar una solicitud MPS cuando se observe habilitado el fallback mediante dicha variable.
- Documentar que esta comprobación no reconstruye necesariamente el estado capturado por PyTorch durante su carga ni elimina sus fallbacks internos.
- No efectuar colocación de tensores, ejecución numérica ni entrenamiento.

## 6. Implementación mediante TDD

Actualizar primero el diseño y los criterios de aceptación según estas decisiones.

Si no aparecen contradicciones materiales con los ADR, requisitos o estándares aprobados, queda autorizada la implementación de la fase 4.

Aplicar RED/GREEN y pruebas de regresión.

Comprobar:

- Importación desde la interfaz pública del subpaquete.
- CPU predeterminada y explícita.
- MPS disponible y no disponible.
- CUDA disponible y no disponible.
- Normalización de cuda a cuda:0.
- Validación de índices lógicos.
- Rechazo de solicitudes inválidas.
- Categorías de excepciones.
- Política de fallback MPS.
- Preservación de configuración global.
- Ausencia de consultas innecesarias a otros backends.
- Preservación de los siete tests existentes de la fase 3.

Utilizar mocks para los escenarios independientes del hardware. No presentar sus resultados como validación efectiva de aceleradores.

## 7. Revisión y entregables

Entregar:

- Diseño actualizado.
- Código de implementación.
- Tests automatizados.
- Evidencia RED/GREEN.
- Resultados de la suite completa.
- Trazabilidad con los 14 requisitos.
- Auditoría de Engineering Standards v1.0.
- Explicación pedagógica del código.
- Revisión técnica independiente.
- Limitaciones y pendientes.

## 8. Restricciones

No modificar el entorno aprobado, las dependencias, el lockfile, los ADR, los requisitos ni los estándares.

No iniciar la fase 5 ni ejecutar E00.

No declarar soporte efectivo de aceleradores basándose únicamente en su detección.

Engram debe continuar funcionando normalmente.

No cerrar formalmente la fase 4 ni realizar commit o push sin mi aprobación expresa.

Presentar los resultados para revisión.

### L7 — Implementation and review evidence
Approved specializedpackage src/see_you/__init__.py, hardware/__init__.py publicreexport, hardware/device.py minimalresolver implemented. CanonicalASCIIindicesrejectleadingzeros, logicalcuda0, strictobservedMPSflag, no silentfallback/globalwrites/tensorops. TDDinitialpublicimportRED scopedonlytothatboundary, thenworking-import23grammarfails/36backendfails, GREEN4/27/75; reservedpytestparameter harnesscollectionerror notbehaviorRED. Phase3original7preserved, worker82pass3.76s, parent82pass4.05s, independent82pass3.81s/baseline7pass2.75s/15scratchprobes0.89s. Independentrelativecwd/fixtureteardownfailures correctedinownscratch, notcandidatedefects. No standalonebuild/typechecker configured, no logs fabricated. Parentdoccheck initiallymisreadregexasMarkdownreference, correctedproseparser54links2anchors51refs0errors;41ESclasses37M1R3C/14reqrowsconfirmed.13protectedfilehashesunchanged. Native review-e8c54761b228a3d4 admittedrisk/resilience, rejectedreadabilitymalformedproofpath; freshSTATUSreofferedonlyreadability/reliability, approvedandacknowledged. NonblockingR2-001 oldresearchproposalwording isseparatelaterwork, notfix/reruntrigger. No phase4closure/phase5/E00/commit/push; userreviewnext.

### L6 — Route and preservation
Design amendment must finish before implementation. Sequential single writer units (not independent parallel behaviors): T2 docs, then T4 code+tests+evidence; context backstop routes workers. Mandatory independent verification for Risk item5, plus due native review. Baseline HEAD8ffc1469281eccb714e6dae83d153d83d0edd88b, existing phase4 Markdown changes preserved. Phase3 script/tests/config/lock/normativefiles protected SHA256 captured; no new environment or dependencies. Root/package __init__ files only as required actual Python package boundaries, not speculative modules. Industrial references guide concrete responsibility boundaries, not framework adoption. No commits or push.

### L8 — Phase-4 closure authorization (verbatim)
# See-You — Aprobación y cierre de la fase 4

He revisado y apruebo la implementación del subpaquete de hardware, su interfaz pública, el contrato y las pruebas automatizadas.

Autorizo expresamente el cierre de la fase 4.

## 1. Observación no bloqueante

Acepto la política conservadora de rechazo de MPS cuando el valor observado de PYTORCH_ENABLE_MPS_FALLBACK es distinto de "0" o de una variable inexistente.

Aclarar documentalmente que esta política también rechaza valores desconocidos y que no demuestra el estado efectivo capturado por PyTorch.

Conservar como mejora menor pendiente la precisión del mensaje de error. No modificar el código ni los tests aprobados durante este cierre.

## 2. Consolidación documental

Registrar:

- Investigación de los seis repositorios profesionales.
- Diseño y contrato aprobados.
- Encapsulamiento mediante el subpaquete hardware.
- Interfaz pública resolve_device().
- Evidencias RED/GREEN.
- 75 casos de prueba de la fase 4.
- 82 tests acumulados aprobados.
- Revisión independiente satisfactoria.
- Aprobación humana.
- Trazabilidad con requisitos y Engineering Standards v1.0.
- Limitaciones y pendientes.

Actualizar el roadmap, registro de investigación y documentación arquitectónica correspondiente.

## 3. Límites

- No modificar código, pruebas ni dependencias.
- No repetir revisiones técnicas ya aprobadas.
- No declarar validada la ejecución efectiva de CPU, MPS o CUDA.
- No cerrar requisitos cuyos criterios dependan de fases posteriores.
- No modificar los ADR, estándares aprobados ni E00.
- No iniciar la fase 5.

## 4. Verificación final

Comprobar la coherencia documental, preservación de archivos técnicos y git diff --check.

Registrar el cierre y checkpoint en Engram conforme a sus protocolos habituales.

Presentar el informe final y la lista exacta de archivos propuestos para el commit.

No realizar commit ni push hasta mi autorización expresa.

### L9 — Phase-4 closure delivery evidence
ExplicitL8humanapproval closes phase4 onlywithinapprovedscope, notCPU/MPS/CUDAworkloadvalidation orfuturedependentfullrequirements. Source/tests/dependencies/config/lock/ADRs/standards/E00unchanged against21filepreclosureSHA256snapshot. SevenMarkdownfiles aligncurrentclosure;63locallinks6fragments0errors,gitdiffcheck0. Initialset-e auxiliarycheckstoppedon gitdiffnoindexcheckexit1 fornewfiles withno whitespaceoutput; diagnosedexpectednoindexdifferenceexit, trackedcheck0. No tests/reviews/install/build/sync repeated. ConservativeMPSobservedpresentnon0rejectsUNKNOWN/false/empty, notcertificationeffectiveTorchloadstate;errorwordingprecisionminorOPENdocumentednotfixed.75phase4cases/82accumulatedpasses prioracceptedproof, independentreview/nativeapproval/humanapproval recordedhistorically. Phase5notstarted. Proposed12completephase4commitpaths, notstaged/committed: README.md;docs/architecture/README.md;docs/architecture/hardware-abstraction-design.md;docs/architecture/hardware-abstraction-validation.md;docs/research/hardware-abstraction-audit.md;docs/research_log.md;docs/roadmap.md;odd/tasks/phase-4-hardware-design.md;src/see_you/__init__.py;src/see_you/hardware/__init__.py;src/see_you/hardware/device.py;tests/test_hardware.py. Exclude.engram/.venv/caches/temp;no commit/push authorized. HEAD8ffc1469281eccb714e6dae83d153d83d0edd88b unchanged.
