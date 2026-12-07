"""مولّد تلقائياً — مكتبة asebind لـ APL.

مكتبة asebind للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية asebind، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ASEBIND_FUNCS = {
    "اسيبيند_إعداد_إعداد_خطأ": "asebind.config.ConfigError",
    "اسيبيند_إعداد_اس_إعداد": "asebind.config.AseConfig",
    "اسيبيند_إعداد_اسيبيند_إعداد": "asebind.config.AsebindConfig",
    "اسيبيند_إعداد_اوتبوت_إعداد": "asebind.config.OutputConfig",
    "اسيبيند_إعداد_بارس_اسيجنمينت": "asebind.config.parse_assignment",
    "اسيبيند_إعداد_بارس_قيمة": "asebind.config.parse_value",
    "اسيبيند_إعداد_بينتشمارك_إعداد": "asebind.config.BenchmarkConfig",
    "اسيبيند_إعداد_تفس_إعداد": "asebind.config.TfsConfig",
    "اسيبيند_إعداد_تول_إعداد": "asebind.config.ToolConfig",
    "اسيبيند_إعداد_تول_وفيريديس": "asebind.config.tool_overrides",
    "اسيبيند_إعداد_جد_يامل": "asebind.config.find_yaml",
    "اسيبيند_إعداد_جينوم_إعداد": "asebind.config.GenomeConfig",
    "اسيبيند_إعداد_حمّل_يامل": "asebind.config.load_yaml",
    "اسيبيند_إعداد_ريساورسيس_إعداد": "asebind.config.ResourcesConfig",
    "اسيبيند_إعداد_ريسولف": "asebind.config.resolve",
    "اسيبيند_إعداد_ريسولفيد_إعداد": "asebind.config.ResolvedConfig",
    "اسيبيند_إعداد_ريسولفيد_إعداد_اس_قاموس": "asebind.config.ResolvedConfig.as_dict",
    "اسيبيند_إعداد_ريسولفيد_إعداد_ليفيس": "asebind.config.ResolvedConfig.leaves",
    "اسيبيند_إعداد_سلورم_إعداد": "asebind.config.SlurmConfig",
    "اسيبيند_إعداد_كونتيكست_إعداد": "asebind.config.ContextConfig",
    "اسيبيند_إعداد_موديل_إعداد": "asebind.config.ModelConfig",
    "اسيبيند_إعداد_يكسامبل_يامل": "asebind.config.example_yaml",
    "اسيبيند_إعداد_يكسيكوتور_إعداد": "asebind.config.ExecutorConfig",
    "اسيبيند_إعداد_ينبوت_إعداد": "asebind.config.InputConfig",
    "اسيبيند_إعداد_ينف_وفيريديس": "asebind.config.env_overrides",
    "اسيبيند_اس_بيتابينوم_بروفيل": "asebind.ase.betabinom.profile",
    "اسيبيند_اس_بيتابينوم_بيانات": "asebind.ase.betabinom.Data",
    "اسيبيند_اس_بيتابينوم_بير_بيرسون": "asebind.ase.betabinom.per_person",
    "اسيبيند_اس_بيتابينوم_تيست_جمّع": "asebind.ase.betabinom.test_group",
    "اسيبيند_اس_بيتابينوم_شغّل": "asebind.ase.betabinom.run",
    "اسيبيند_اس_بيتابينوم_فيت": "asebind.ase.betabinom.Fit",
    "اسيبيند_اس_بيتابينوم_فيت_2": "asebind.ase.betabinom.fit",
    "اسيبيند_اس_بيتابينوم_لوجليك": "asebind.ase.betabinom.loglik",
    "اسيبيند_بريديكت_أضف_موديل_فيتوريس": "asebind.predict.add_model_features",
    "اسيبيند_بريديكت_شغّل": "asebind.predict.run",
    "اسيبيند_بينتشمارك_اسبداتا_اتاتش_سيل_أسطر": "asebind.benchmark.asbdata.attach_cell_lines",
    "اسيبيند_بينتشمارك_اسبداتا_اقرأ_بروسيسيد": "asebind.benchmark.asbdata.read_processed",
    "اسيبيند_بينتشمارك_اسبداتا_اقرأ_سيكوينسيس": "asebind.benchmark.asbdata.read_sequences",
    "اسيبيند_بينتشمارك_اسبداتا_سواب_اليليس": "asebind.benchmark.asbdata.swap_alleles",
    "اسيبيند_بينتشمارك_اسبداتا_فيتور_ماتريكس": "asebind.benchmark.asbdata.feature_matrix",
    "اسيبيند_بينتشمارك_اسبداتا_نورماليس_تف": "asebind.benchmark.asbdata.normalise_tf",
    "اسيبيند_بينتشمارك_ريتيست_شغّل": "asebind.benchmark.retest.run",
    "اسيبيند_بينتشمارك_سبليتس_سنبيبوت_عشوائي": "asebind.benchmark.splits.snpebot_random",
    "اسيبيند_بينتشمارك_سبليتس_ماك_سبليتس": "asebind.benchmark.splits.make_splits",
    "اسيبيند_بينتشمارك_فيتوريس_فرق_موتيف": "asebind.benchmark.features.delta_motif",
    "اسيبيند_بينتشمارك_فيتوريس_فرق_يسكور": "asebind.benchmark.features.delta_escore",
    "اسيبيند_بينتشمارك_فيتوريس_كن_جريد": "asebind.benchmark.features.cnn_grid",
    "اسيبيند_بينتشمارك_فيتوريس_ينجينيريد": "asebind.benchmark.features.engineered",
    "اسيبيند_بينتشمارك_كلين_كلين": "asebind.benchmark.clean.clean",
    "اسيبيند_بينتشمارك_موديلس_انتيسيميتريك": "asebind.benchmark.models.Antisymmetric",
    "اسيبيند_بينتشمارك_موديلس_انتيسيميتريك_بريديكت_بروبا": "asebind.benchmark.models.Antisymmetric.predict_proba",
    "اسيبيند_بينتشمارك_موديلس_انتيسيميتريك_فيت": "asebind.benchmark.models.Antisymmetric.fit",
    "اسيبيند_بينتشمارك_موديلس_بويلد": "asebind.benchmark.models.build",
    "اسيبيند_بينتشمارك_موديلس_سك_موديل": "asebind.benchmark.models.SkModel",
    "اسيبيند_بينتشمارك_موديلس_سك_موديل_بريديكت_بروبا": "asebind.benchmark.models.SkModel.predict_proba",
    "اسيبيند_بينتشمارك_موديلس_سك_موديل_فيت": "asebind.benchmark.models.SkModel.fit",
    "اسيبيند_بينتشمارك_موديلس_سنبيبوت_CNN": "asebind.benchmark.models.SnpebotCNN",
    "اسيبيند_بينتشمارك_موديلس_سنبيبوت_CNN_بريديكت_بروبا": "asebind.benchmark.models.SnpebotCNN.predict_proba",
    "اسيبيند_بينتشمارك_موديلس_سنبيبوت_CNN_فيت": "asebind.benchmark.models.SnpebotCNN.fit",
    "اسيبيند_بينتشمارك_موديلس_ينكود": "asebind.benchmark.models.encode",
    "اسيبيند_بينتشمارك_ميتريكس_سكوريس": "asebind.benchmark.metrics.scores",
    "اسيبيند_بينتشمارك_ميتريكس_فليب_معدل": "asebind.benchmark.metrics.flip_rate",
    "اسيبيند_تولس_افتراضي_رونير": "asebind.tools.default_runner",
    "اسيبيند_تولس_ريسولف_تول": "asebind.tools.resolve_tool",
    "اسيبيند_تولس_ريسولف_كل": "asebind.tools.resolve_all",
    "اسيبيند_تولس_ريسولفيد_تول": "asebind.tools.ResolvedTool",
    "اسيبيند_تولس_ريسولفيد_تول_ارجف": "asebind.tools.ResolvedTool.argv",
    "اسيبيند_رونريكورد_اكتب_ريكورد": "asebind.runrecord.write_record",
    "اسيبيند_رونريكورد_باكاج_فيرسيونس": "asebind.runrecord.package_versions",
    "اسيبيند_رونريكورد_بويلد_ريكورد": "asebind.runrecord.build_record",
    "اسيبيند_رونريكورد_ريساورك_ينتري": "asebind.runrecord.resource_entry",
    "اسيبيند_رونريكورد_شا_256": "asebind.runrecord.sha256",
    "اسيبيند_ريساورسيس_انسيسترال_انسيسترال": "asebind.resources.ancestral.Ancestral",
    "اسيبيند_ريساورسيس_انسيسترال_انسيسترال_أساس": "asebind.resources.ancestral.Ancestral.base",
    "اسيبيند_ريساورسيس_انسيسترال_انسيسترال_أغلق": "asebind.resources.ancestral.Ancestral.close",
    "اسيبيند_ريساورسيس_انسيسترال_انسيسترال_فروم_ريساورسيس": "asebind.resources.ancestral.Ancestral.from_resources",
    "اسيبيند_ريساورسيس_انسيسترال_انسيسترال_فيتوريس": "asebind.resources.ancestral.ancestral_features",
    "اسيبيند_ريساورسيس_جينوم_بويلد_في": "asebind.resources.genome.build_fai",
    "اسيبيند_ريساورسيس_جينوم_فاستا": "asebind.resources.genome.Fasta",
    "اسيبيند_ريساورسيس_جينوم_فاستا_أساس": "asebind.resources.genome.Fasta.base",
    "اسيبيند_ريساورسيس_جينوم_فاستا_أغلق": "asebind.resources.genome.Fasta.close",
    "اسيبيند_ريساورسيس_جينوم_فاستا_تشروم_اسم": "asebind.resources.genome.Fasta.chrom_name",
    "اسيبيند_ريساورسيس_جينوم_فاستا_طول": "asebind.resources.genome.Fasta.length",
    "اسيبيند_ريساورسيس_جينوم_فاستا_فيتش": "asebind.resources.genome.Fasta.fetch",
    "اسيبيند_ريساورسيس_ريجيستري_ريساورك": "asebind.resources.registry.Resource",
    "اسيبيند_ريساورسيس_ريجيستري_ملف_سبيك": "asebind.resources.registry.FileSpec",
    "اسيبيند_ريساورسيس_فيتش_ريجيستير": "asebind.resources.fetch.register",
    "اسيبيند_ريساورسيس_فيتش_ريساورك_ملف": "asebind.resources.fetch.resource_file",
    "اسيبيند_ريساورسيس_فيتش_ساف_فك_الضم": "asebind.resources.fetch.safe_unzip",
    "اسيبيند_ريساورسيس_فيتش_ساف_ونتار": "asebind.resources.fetch.safe_untar",
    "اسيبيند_ريساورسيس_فيتش_فيتش": "asebind.resources.fetch.fetch",
    "اسيبيند_ريساورسيس_فيتش_فيتش_خطأ": "asebind.resources.fetch.FetchError",
    "اسيبيند_ريساورسيس_فيتش_مانيفيست": "asebind.resources.fetch.manifest",
    "اسيبيند_ريساورسيس_فيتش_ملف_هاشيس": "asebind.resources.fetch.file_hashes",
    "اسيبيند_ريساورسيس_كونسيرفاتيون_افتح_تراكس": "asebind.resources.conservation.open_tracks",
    "اسيبيند_ريساورسيس_كونسيرفاتيون_كونسيرفاتيون_فيتوريس": "asebind.resources.conservation.conservation_features",
    "اسيبيند_فينيماب_بيب": "asebind.finemap.pip",
    "اسيبيند_فينيماب_تشوس_لامبدا": "asebind.finemap.choose_lambda",
    "اسيبيند_فينيماب_رانك_ميتريكس": "asebind.finemap.rank_metrics",
    "اسيبيند_فينيماب_ز_فروم_ب": "asebind.finemap.z_from_p",
    "اسيبيند_فينيماب_سجل_ابف": "asebind.finemap.log_abf",
    "اسيبيند_كلي_حالة": "asebind.cli.State",
    "اسيبيند_كلي_حالة_ريسولفيد": "asebind.cli.State.resolved",
    "اسيبيند_كلي_موديل_جينوم_فور": "asebind.cli_model.genome_for",
    "اسيبيند_كلي_مين": "asebind.cli.main",
    "اسيبيند_مبرا_به": "asebind.mpra.bh",
    "اسيبيند_مبرا_سكيو": "asebind.mpra.skew",
    "اسيبيند_موتيفس_بوم_اقرأ_ميم": "asebind.motifs.pwm.read_meme",
    "اسيبيند_موتيفس_بوم_حسب_تف": "asebind.motifs.pwm.by_tf",
    "اسيبيند_موتيفس_بوم_سكان_سنب": "asebind.motifs.pwm.scan_snp",
    "اسيبيند_موتيفس_بوم_موتيف": "asebind.motifs.pwm.Motif",
    "اسيبيند_موتيفس_بوم_موتيف_اعكس_كومبليمينت": "asebind.motifs.pwm.Motif.reverse_complement",
    "اسيبيند_موتيفس_بوم_موتيف_بفالوي": "asebind.motifs.pwm.Motif.pvalue",
    "اسيبيند_موتيفس_بوم_موتيف_سكان_ماتريكس": "asebind.motifs.pwm.Motif.scan_matrix",
    "اسيبيند_موتيفس_بوم_موتيف_لوجودس": "asebind.motifs.pwm.Motif.logodds",
    "اسيبيند_موتيفس_بوم_موتيف_معلومات": "asebind.motifs.pwm.Motif.info",
    "اسيبيند_موتيفس_بوم_هوكوموكو_تفس": "asebind.motifs.pwm.hocomoco_tfs",
    "اسيبيند_موتيفس_بوم_هوكوموكو_ونيبروت_سيمبولس": "asebind.motifs.pwm.hocomoco_uniprot_symbols",
    "اسيبيند_موتيفس_بوم_واحد_هوت": "asebind.motifs.pwm.one_hot",
    "اسيبيند_موتيفس_يسكور_بويلد_ذاكرة_مؤقتة": "asebind.motifs.escore.build_cache",
    "اسيبيند_موتيفس_يسكور_ريفكومب": "asebind.motifs.escore.revcomp",
    "اسيبيند_موتيفس_يسكور_كولومن_تف": "asebind.motifs.escore.column_tf",
    "اسيبيند_موتيفس_يسكور_يسكور_تابل": "asebind.motifs.escore.EscoreTable",
    "اسيبيند_موتيفس_يسكور_يسكور_تابل_تف_ماتريكس": "asebind.motifs.escore.EscoreTable.tf_matrix",
    "اسيبيند_موتيفس_يسكور_يسكور_تابل_تفس": "asebind.motifs.escore.EscoreTable.tfs",
    "اسيبيند_موتيفس_يسكور_يسكور_تابل_كمير_روس": "asebind.motifs.escore.EscoreTable.kmer_rows",
    "اسيبيند_موتيفس_يسكور_يسكور_فيتوريس": "asebind.motifs.escore.escore_features",
    "اسيبيند_موديل_اداسترا_اقرأ_تف": "asebind.model.adastra.read_tf",
    "اسيبيند_موديل_اداسترا_بويلد_لابيلس": "asebind.model.adastra.build_labels",
    "اسيبيند_موديل_اداسترا_تف_سيمبول": "asebind.model.adastra.tf_symbol",
    "اسيبيند_موديل_اداسترا_لابيل_تابل": "asebind.model.adastra.label_table",
    "اسيبيند_موديل_ترين_ترين_فينال": "asebind.model.train.train_final",
    "اسيبيند_موديل_ترين_ريليابيليتي": "asebind.model.train.reliability",
    "اسيبيند_موديل_ترين_فيت_موديل": "asebind.model.train.fit_model",
    "اسيبيند_موديل_ترين_موديل_فيتوريس": "asebind.model.train.model_features",
    "اسيبيند_موديل_ترين_وف_كاليبراتيد": "asebind.model.train.oof_calibrated",
    "اسيبيند_موديل_ترين_يفال_ونيتس": "asebind.model.train.eval_units",
    "اسيبيند_موديل_ترين_يفالوات": "asebind.model.train.evaluate",
    "اسيبيند_موديل_ترين_يك": "asebind.model.train.ece",
    "اسيبيند_موديل_فيتوريس_بويلد": "asebind.model.features.build",
    "اسيبيند_موديل_فيتوريس_تف_فيتوريس": "asebind.model.features.tf_features",
    "اسيبيند_موديل_فيتوريس_سواب": "asebind.model.features.swap",
    "اسيبيند_موديل_فيتوريس_فلانكس": "asebind.model.features.flanks",
    "اسيبيند_موديل_فيتوريس_كونتيكست": "asebind.model.features.Context",
    "اسيبيند_موديل_فيتوريس_ويث_اليل": "asebind.model.features.with_allele",
    "اسيبيند_موديل_كلاسيفير_بيندينج_موديل": "asebind.model.classifier.BindingModel",
    "اسيبيند_موديل_كلاسيفير_بيندينج_موديل_بريديكت_بروبا": "asebind.model.classifier.BindingModel.predict_proba",
    "اسيبيند_موديل_كلاسيفير_بيندينج_موديل_بريديكت_راو": "asebind.model.classifier.BindingModel.predict_raw",
    "اسيبيند_موديل_كلاسيفير_بيندينج_موديل_حمّل": "asebind.model.classifier.BindingModel.load",
    "اسيبيند_موديل_كلاسيفير_بيندينج_موديل_ساف": "asebind.model.classifier.BindingModel.save",
    "اسيبيند_موديل_كلاسيفير_بيندينج_موديل_فيت": "asebind.model.classifier.BindingModel.fit",
    "اسيبيند_موديل_كلاسيفير_كاليبراتور": "asebind.model.classifier.Calibrator",
    "اسيبيند_موديل_كلاسيفير_كاليبراتور_فيت": "asebind.model.classifier.Calibrator.fit",
    "اسيبيند_موديل_كلاسيفير_ينكود": "asebind.model.classifier.encode",
    "اسيبيند_موديل_كونتيكست_تير": "asebind.model.context.tier",
    "اسيبيند_موديل_كونتيكست_حمّل_كونتيكست": "asebind.model.context.load_context",
    "اسيبيند_موديل_كونتيكست_حمّل_موتيفس": "asebind.model.context.load_motifs",
    "اسيبيند_موديل_كونتيكست_ونيبروت_سيمبولس": "asebind.model.context.uniprot_symbols",
    "اسيبيند_موديل_وثير_موتيفس_بويلد": "asebind.model.other_motifs.build",
    "اسيبيند_موديل_وثير_موتيفس_رو_فيتوريس": "asebind.model.other_motifs.row_features",
    "اسيبيند_موديل_وثير_موتيفس_سكان_سنبس": "asebind.model.other_motifs.scan_snps",
    "اسيبيند_موديل_وثير_موتيفس_سكانير": "asebind.model.other_motifs.Scanner",
    "اسيبيند_موديل_وثير_موتيفس_سكانير_بيست_لب": "asebind.model.other_motifs.Scanner.best_lp",
    "اسيبيند_هابلوتيب_سكوريس": "asebind.haplotype.scores",
    "اسيبيند_هابلوتيب_كومبار": "asebind.haplotype.compare",
    "اسيبيند_هابلوتيب_كونتريبوتيونس": "asebind.haplotype.contributions",
    "اسيبيند_يو_فاريانتس_اقرأ_فاريانتس": "asebind.io.variants.read_variants",
    "اسيبيند_يو_فاريانتس_بويلد_تشيك": "asebind.io.variants.build_check",
    "اسيبيند_يو_فاريانتس_تشيك_اليليس": "asebind.io.variants.check_alleles",
}

ASEBIND_CONSTS = {
    "اسيبيند_إعداد_ENV_بريفيكس": "asebind.config.ENV_PREFIX",
    "اسيبيند_إعداد_افتراضي_ساورك": "asebind.config.DEFAULT_SOURCE",
    "اسيبيند_بريديكت_CALL_MIN_P": "asebind.predict.CALL_MIN_P",
    "اسيبيند_بينتشمارك_ريتيست_MIN_TF_ROWS": "asebind.benchmark.retest.MIN_TF_ROWS",
    "اسيبيند_بينتشمارك_فيتوريس_P_FLOOR": "asebind.benchmark.features.P_FLOOR",
    "اسيبيند_تولس_CLEAN_بيثون_ENV": "asebind.tools.CLEAN_PYTHON_ENV",
    "اسيبيند_رونريكورد_ريكورد_NAME": "asebind.runrecord.RECORD_NAME",
    "اسيبيند_ريساورسيس_فيتش_CHUNK": "asebind.resources.fetch.CHUNK",
    "اسيبيند_ريساورسيس_فيتش_مانيفيست_2": "asebind.resources.fetch.MANIFEST",
    "اسيبيند_موتيفس_بوم_BASES": "asebind.motifs.pwm.BASES",
    "اسيبيند_موتيفس_بوم_SCALE": "asebind.motifs.pwm.SCALE",
    "اسيبيند_موتيفس_بوم_بسيودو": "asebind.motifs.pwm.PSEUDO",
    "اسيبيند_موديل_فيتوريس_FLANK": "asebind.model.features.FLANK",
    "اسيبيند_موديل_فيتوريس_SITE_LP": "asebind.model.features.SITE_LP",
    "اسيبيند_موديل_كونتيكست_يسكور_CACHE": "asebind.model.context.ESCORE_CACHE",
    "اسيبيند_موديل_وثير_موتيفس_FLANK": "asebind.model.other_motifs.FLANK",
    "اسيبيند_موديل_وثير_موتيفس_SITE_LP": "asebind.model.other_motifs.SITE_LP",
}

IMPORT_MODULES = ['asebind', 'asebind.ase.betabinom', 'asebind.benchmark.asbdata', 'asebind.benchmark.clean', 'asebind.benchmark.features', 'asebind.benchmark.metrics', 'asebind.benchmark.models', 'asebind.benchmark.retest', 'asebind.benchmark.splits', 'asebind.cli', 'asebind.cli_model', 'asebind.config', 'asebind.finemap', 'asebind.haplotype', 'asebind.io.variants', 'asebind.model.adastra', 'asebind.model.classifier', 'asebind.model.context', 'asebind.model.features', 'asebind.model.other_motifs', 'asebind.model.train', 'asebind.motifs.escore', 'asebind.motifs.pwm', 'asebind.mpra', 'asebind.predict', 'asebind.resources.ancestral', 'asebind.resources.conservation', 'asebind.resources.fetch', 'asebind.resources.genome', 'asebind.resources.registry', 'asebind.runrecord', 'asebind.tools']
IMPORT_CHECK = r"(?<![\w.])(?:asebind)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ASEBIND_HELP = [
    "# asebind - مكتبة asebind للغة APL",
]

_ASEBIND_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _asebind_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ASEBIND_CONSTS:
        return ASEBIND_CONSTS[word]
    if word in ASEBIND_FUNCS:
        return ASEBIND_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ASEBIND_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ASEBIND_TOKEN.sub(_asebind_replace, text)
