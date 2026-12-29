Last updated: 2026-12-07

# مكتبة asebind للغة APL

مكتبة asebind للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `asebind`.

## التثبيت

```
عمار مكتبة تحميل asebind
```

أو من داخل مشروعك:

```apl
استورد asebind
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `asebind`، فلازم تكون متسطبة:

```
pip install asebind
```

## الكلمات اللي بتضيفها

**186 عنصراً عربياً** (الدوال: 169، الثوابت: 17).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `اسيبيند_إعداد_إعداد_خطأ` | `asebind.config.ConfigError` | دالة |
| `اسيبيند_إعداد_اس_إعداد` | `asebind.config.AseConfig` | دالة |
| `اسيبيند_إعداد_اسيبيند_إعداد` | `asebind.config.AsebindConfig` | دالة |
| `اسيبيند_إعداد_اوتبوت_إعداد` | `asebind.config.OutputConfig` | دالة |
| `اسيبيند_إعداد_بارس_اسيجنمينت` | `asebind.config.parse_assignment` | دالة |
| `اسيبيند_إعداد_بارس_قيمة` | `asebind.config.parse_value` | دالة |
| `اسيبيند_إعداد_بينتشمارك_إعداد` | `asebind.config.BenchmarkConfig` | دالة |
| `اسيبيند_إعداد_تفس_إعداد` | `asebind.config.TfsConfig` | دالة |
| `اسيبيند_إعداد_تول_إعداد` | `asebind.config.ToolConfig` | دالة |
| `اسيبيند_إعداد_تول_وفيريديس` | `asebind.config.tool_overrides` | دالة |
| `اسيبيند_إعداد_جد_يامل` | `asebind.config.find_yaml` | دالة |
| `اسيبيند_إعداد_جينوم_إعداد` | `asebind.config.GenomeConfig` | دالة |
| `اسيبيند_إعداد_حمّل_يامل` | `asebind.config.load_yaml` | دالة |
| `اسيبيند_إعداد_ريساورسيس_إعداد` | `asebind.config.ResourcesConfig` | دالة |
| `اسيبيند_إعداد_ريسولف` | `asebind.config.resolve` | دالة |
| `اسيبيند_إعداد_ريسولفيد_إعداد` | `asebind.config.ResolvedConfig` | دالة |
| `اسيبيند_إعداد_ريسولفيد_إعداد_اس_قاموس` | `asebind.config.ResolvedConfig.as_dict` | دالة |
| `اسيبيند_إعداد_ريسولفيد_إعداد_ليفيس` | `asebind.config.ResolvedConfig.leaves` | دالة |
| `اسيبيند_إعداد_سلورم_إعداد` | `asebind.config.SlurmConfig` | دالة |
| `اسيبيند_إعداد_كونتيكست_إعداد` | `asebind.config.ContextConfig` | دالة |
| `اسيبيند_إعداد_موديل_إعداد` | `asebind.config.ModelConfig` | دالة |
| `اسيبيند_إعداد_يكسامبل_يامل` | `asebind.config.example_yaml` | دالة |
| `اسيبيند_إعداد_يكسيكوتور_إعداد` | `asebind.config.ExecutorConfig` | دالة |
| `اسيبيند_إعداد_ينبوت_إعداد` | `asebind.config.InputConfig` | دالة |
| `اسيبيند_إعداد_ينف_وفيريديس` | `asebind.config.env_overrides` | دالة |
| `اسيبيند_اس_بيتابينوم_بروفيل` | `asebind.ase.betabinom.profile` | دالة |
| `اسيبيند_اس_بيتابينوم_بيانات` | `asebind.ase.betabinom.Data` | دالة |
| `اسيبيند_اس_بيتابينوم_بير_بيرسون` | `asebind.ase.betabinom.per_person` | دالة |
| `اسيبيند_اس_بيتابينوم_تيست_جمّع` | `asebind.ase.betabinom.test_group` | دالة |
| `اسيبيند_اس_بيتابينوم_شغّل` | `asebind.ase.betabinom.run` | دالة |
| `اسيبيند_اس_بيتابينوم_فيت` | `asebind.ase.betabinom.Fit` | دالة |
| `اسيبيند_اس_بيتابينوم_فيت_2` | `asebind.ase.betabinom.fit` | دالة |
| `اسيبيند_اس_بيتابينوم_لوجليك` | `asebind.ase.betabinom.loglik` | دالة |
| `اسيبيند_بريديكت_أضف_موديل_فيتوريس` | `asebind.predict.add_model_features` | دالة |
| `اسيبيند_بريديكت_شغّل` | `asebind.predict.run` | دالة |
| `اسيبيند_بينتشمارك_اسبداتا_اتاتش_سيل_أسطر` | `asebind.benchmark.asbdata.attach_cell_lines` | دالة |
| `اسيبيند_بينتشمارك_اسبداتا_اقرأ_بروسيسيد` | `asebind.benchmark.asbdata.read_processed` | دالة |
| `اسيبيند_بينتشمارك_اسبداتا_اقرأ_سيكوينسيس` | `asebind.benchmark.asbdata.read_sequences` | دالة |
| `اسيبيند_بينتشمارك_اسبداتا_سواب_اليليس` | `asebind.benchmark.asbdata.swap_alleles` | دالة |
| `اسيبيند_بينتشمارك_اسبداتا_فيتور_ماتريكس` | `asebind.benchmark.asbdata.feature_matrix` | دالة |
| `اسيبيند_بينتشمارك_اسبداتا_نورماليس_تف` | `asebind.benchmark.asbdata.normalise_tf` | دالة |
| `اسيبيند_بينتشمارك_ريتيست_شغّل` | `asebind.benchmark.retest.run` | دالة |
| `اسيبيند_بينتشمارك_سبليتس_سنبيبوت_عشوائي` | `asebind.benchmark.splits.snpebot_random` | دالة |
| `اسيبيند_بينتشمارك_سبليتس_ماك_سبليتس` | `asebind.benchmark.splits.make_splits` | دالة |
| `اسيبيند_بينتشمارك_فيتوريس_فرق_موتيف` | `asebind.benchmark.features.delta_motif` | دالة |
| `اسيبيند_بينتشمارك_فيتوريس_فرق_يسكور` | `asebind.benchmark.features.delta_escore` | دالة |
| `اسيبيند_بينتشمارك_فيتوريس_كن_جريد` | `asebind.benchmark.features.cnn_grid` | دالة |
| `اسيبيند_بينتشمارك_فيتوريس_ينجينيريد` | `asebind.benchmark.features.engineered` | دالة |
| `اسيبيند_بينتشمارك_كلين_كلين` | `asebind.benchmark.clean.clean` | دالة |
| `اسيبيند_بينتشمارك_موديلس_انتيسيميتريك` | `asebind.benchmark.models.Antisymmetric` | دالة |
| `اسيبيند_بينتشمارك_موديلس_انتيسيميتريك_بريديكت_بروبا` | `asebind.benchmark.models.Antisymmetric.predict_proba` | دالة |
| `اسيبيند_بينتشمارك_موديلس_انتيسيميتريك_فيت` | `asebind.benchmark.models.Antisymmetric.fit` | دالة |
| `اسيبيند_بينتشمارك_موديلس_بويلد` | `asebind.benchmark.models.build` | دالة |
| `اسيبيند_بينتشمارك_موديلس_سك_موديل` | `asebind.benchmark.models.SkModel` | دالة |
| `اسيبيند_بينتشمارك_موديلس_سك_موديل_بريديكت_بروبا` | `asebind.benchmark.models.SkModel.predict_proba` | دالة |
| `اسيبيند_بينتشمارك_موديلس_سك_موديل_فيت` | `asebind.benchmark.models.SkModel.fit` | دالة |
| `اسيبيند_بينتشمارك_موديلس_سنبيبوت_CNN` | `asebind.benchmark.models.SnpebotCNN` | دالة |
| `اسيبيند_بينتشمارك_موديلس_سنبيبوت_CNN_بريديكت_بروبا` | `asebind.benchmark.models.SnpebotCNN.predict_proba` | دالة |
| `اسيبيند_بينتشمارك_موديلس_سنبيبوت_CNN_فيت` | `asebind.benchmark.models.SnpebotCNN.fit` | دالة |
| `اسيبيند_بينتشمارك_موديلس_ينكود` | `asebind.benchmark.models.encode` | دالة |
| `اسيبيند_بينتشمارك_ميتريكس_سكوريس` | `asebind.benchmark.metrics.scores` | دالة |
| `اسيبيند_بينتشمارك_ميتريكس_فليب_معدل` | `asebind.benchmark.metrics.flip_rate` | دالة |
| `اسيبيند_تولس_افتراضي_رونير` | `asebind.tools.default_runner` | دالة |
| `اسيبيند_تولس_ريسولف_تول` | `asebind.tools.resolve_tool` | دالة |
| `اسيبيند_تولس_ريسولف_كل` | `asebind.tools.resolve_all` | دالة |
| `اسيبيند_تولس_ريسولفيد_تول` | `asebind.tools.ResolvedTool` | دالة |
| `اسيبيند_تولس_ريسولفيد_تول_ارجف` | `asebind.tools.ResolvedTool.argv` | دالة |
| `اسيبيند_رونريكورد_اكتب_ريكورد` | `asebind.runrecord.write_record` | دالة |
| `اسيبيند_رونريكورد_باكاج_فيرسيونس` | `asebind.runrecord.package_versions` | دالة |
| `اسيبيند_رونريكورد_بويلد_ريكورد` | `asebind.runrecord.build_record` | دالة |
| `اسيبيند_رونريكورد_ريساورك_ينتري` | `asebind.runrecord.resource_entry` | دالة |
| `اسيبيند_رونريكورد_شا_256` | `asebind.runrecord.sha256` | دالة |
| `اسيبيند_ريساورسيس_انسيسترال_انسيسترال` | `asebind.resources.ancestral.Ancestral` | دالة |
| `اسيبيند_ريساورسيس_انسيسترال_انسيسترال_أساس` | `asebind.resources.ancestral.Ancestral.base` | دالة |
| `اسيبيند_ريساورسيس_انسيسترال_انسيسترال_أغلق` | `asebind.resources.ancestral.Ancestral.close` | دالة |
| `اسيبيند_ريساورسيس_انسيسترال_انسيسترال_فروم_ريساورسيس` | `asebind.resources.ancestral.Ancestral.from_resources` | دالة |
| `اسيبيند_ريساورسيس_انسيسترال_انسيسترال_فيتوريس` | `asebind.resources.ancestral.ancestral_features` | دالة |
| `اسيبيند_ريساورسيس_جينوم_بويلد_في` | `asebind.resources.genome.build_fai` | دالة |
| `اسيبيند_ريساورسيس_جينوم_فاستا` | `asebind.resources.genome.Fasta` | دالة |
| `اسيبيند_ريساورسيس_جينوم_فاستا_أساس` | `asebind.resources.genome.Fasta.base` | دالة |
| `اسيبيند_ريساورسيس_جينوم_فاستا_أغلق` | `asebind.resources.genome.Fasta.close` | دالة |
| `اسيبيند_ريساورسيس_جينوم_فاستا_تشروم_اسم` | `asebind.resources.genome.Fasta.chrom_name` | دالة |
| `اسيبيند_ريساورسيس_جينوم_فاستا_طول` | `asebind.resources.genome.Fasta.length` | دالة |
| `اسيبيند_ريساورسيس_جينوم_فاستا_فيتش` | `asebind.resources.genome.Fasta.fetch` | دالة |
| `اسيبيند_ريساورسيس_ريجيستري_ريساورك` | `asebind.resources.registry.Resource` | دالة |
| `اسيبيند_ريساورسيس_ريجيستري_ملف_سبيك` | `asebind.resources.registry.FileSpec` | دالة |
| `اسيبيند_ريساورسيس_فيتش_ريجيستير` | `asebind.resources.fetch.register` | دالة |
| `اسيبيند_ريساورسيس_فيتش_ريساورك_ملف` | `asebind.resources.fetch.resource_file` | دالة |
| `اسيبيند_ريساورسيس_فيتش_ساف_فك_الضم` | `asebind.resources.fetch.safe_unzip` | دالة |
| `اسيبيند_ريساورسيس_فيتش_ساف_ونتار` | `asebind.resources.fetch.safe_untar` | دالة |
| `اسيبيند_ريساورسيس_فيتش_فيتش` | `asebind.resources.fetch.fetch` | دالة |
| `اسيبيند_ريساورسيس_فيتش_فيتش_خطأ` | `asebind.resources.fetch.FetchError` | دالة |
| `اسيبيند_ريساورسيس_فيتش_مانيفيست` | `asebind.resources.fetch.manifest` | دالة |
| `اسيبيند_ريساورسيس_فيتش_ملف_هاشيس` | `asebind.resources.fetch.file_hashes` | دالة |
| `اسيبيند_ريساورسيس_كونسيرفاتيون_افتح_تراكس` | `asebind.resources.conservation.open_tracks` | دالة |
| `اسيبيند_ريساورسيس_كونسيرفاتيون_كونسيرفاتيون_فيتوريس` | `asebind.resources.conservation.conservation_features` | دالة |
| `اسيبيند_فينيماب_بيب` | `asebind.finemap.pip` | دالة |
| `اسيبيند_فينيماب_تشوس_لامبدا` | `asebind.finemap.choose_lambda` | دالة |
| `اسيبيند_فينيماب_رانك_ميتريكس` | `asebind.finemap.rank_metrics` | دالة |
| `اسيبيند_فينيماب_ز_فروم_ب` | `asebind.finemap.z_from_p` | دالة |
| `اسيبيند_فينيماب_سجل_ابف` | `asebind.finemap.log_abf` | دالة |
| `اسيبيند_كلي_حالة` | `asebind.cli.State` | دالة |
| `اسيبيند_كلي_حالة_ريسولفيد` | `asebind.cli.State.resolved` | دالة |
| `اسيبيند_كلي_موديل_جينوم_فور` | `asebind.cli_model.genome_for` | دالة |
| `اسيبيند_كلي_مين` | `asebind.cli.main` | دالة |
| `اسيبيند_مبرا_به` | `asebind.mpra.bh` | دالة |
| `اسيبيند_مبرا_سكيو` | `asebind.mpra.skew` | دالة |
| `اسيبيند_موتيفس_بوم_اقرأ_ميم` | `asebind.motifs.pwm.read_meme` | دالة |
| `اسيبيند_موتيفس_بوم_حسب_تف` | `asebind.motifs.pwm.by_tf` | دالة |
| `اسيبيند_موتيفس_بوم_سكان_سنب` | `asebind.motifs.pwm.scan_snp` | دالة |
| `اسيبيند_موتيفس_بوم_موتيف` | `asebind.motifs.pwm.Motif` | دالة |
| `اسيبيند_موتيفس_بوم_موتيف_اعكس_كومبليمينت` | `asebind.motifs.pwm.Motif.reverse_complement` | دالة |
| `اسيبيند_موتيفس_بوم_موتيف_بفالوي` | `asebind.motifs.pwm.Motif.pvalue` | دالة |
| `اسيبيند_موتيفس_بوم_موتيف_سكان_ماتريكس` | `asebind.motifs.pwm.Motif.scan_matrix` | دالة |
| `اسيبيند_موتيفس_بوم_موتيف_لوجودس` | `asebind.motifs.pwm.Motif.logodds` | دالة |
| `اسيبيند_موتيفس_بوم_موتيف_معلومات` | `asebind.motifs.pwm.Motif.info` | دالة |
| `اسيبيند_موتيفس_بوم_هوكوموكو_تفس` | `asebind.motifs.pwm.hocomoco_tfs` | دالة |
| `اسيبيند_موتيفس_بوم_هوكوموكو_ونيبروت_سيمبولس` | `asebind.motifs.pwm.hocomoco_uniprot_symbols` | دالة |
| `اسيبيند_موتيفس_بوم_واحد_هوت` | `asebind.motifs.pwm.one_hot` | دالة |
| `اسيبيند_موتيفس_يسكور_بويلد_ذاكرة_مؤقتة` | `asebind.motifs.escore.build_cache` | دالة |
| `اسيبيند_موتيفس_يسكور_ريفكومب` | `asebind.motifs.escore.revcomp` | دالة |
| `اسيبيند_موتيفس_يسكور_كولومن_تف` | `asebind.motifs.escore.column_tf` | دالة |
| `اسيبيند_موتيفس_يسكور_يسكور_تابل` | `asebind.motifs.escore.EscoreTable` | دالة |
| `اسيبيند_موتيفس_يسكور_يسكور_تابل_تف_ماتريكس` | `asebind.motifs.escore.EscoreTable.tf_matrix` | دالة |
| `اسيبيند_موتيفس_يسكور_يسكور_تابل_تفس` | `asebind.motifs.escore.EscoreTable.tfs` | دالة |
| `اسيبيند_موتيفس_يسكور_يسكور_تابل_كمير_روس` | `asebind.motifs.escore.EscoreTable.kmer_rows` | دالة |
| `اسيبيند_موتيفس_يسكور_يسكور_فيتوريس` | `asebind.motifs.escore.escore_features` | دالة |
| `اسيبيند_موديل_اداسترا_اقرأ_تف` | `asebind.model.adastra.read_tf` | دالة |
| `اسيبيند_موديل_اداسترا_بويلد_لابيلس` | `asebind.model.adastra.build_labels` | دالة |
| `اسيبيند_موديل_اداسترا_تف_سيمبول` | `asebind.model.adastra.tf_symbol` | دالة |
| `اسيبيند_موديل_اداسترا_لابيل_تابل` | `asebind.model.adastra.label_table` | دالة |
| `اسيبيند_موديل_ترين_ترين_فينال` | `asebind.model.train.train_final` | دالة |
| `اسيبيند_موديل_ترين_ريليابيليتي` | `asebind.model.train.reliability` | دالة |
| `اسيبيند_موديل_ترين_فيت_موديل` | `asebind.model.train.fit_model` | دالة |
| `اسيبيند_موديل_ترين_موديل_فيتوريس` | `asebind.model.train.model_features` | دالة |
| `اسيبيند_موديل_ترين_وف_كاليبراتيد` | `asebind.model.train.oof_calibrated` | دالة |
| `اسيبيند_موديل_ترين_يفال_ونيتس` | `asebind.model.train.eval_units` | دالة |
| `اسيبيند_موديل_ترين_يفالوات` | `asebind.model.train.evaluate` | دالة |
| `اسيبيند_موديل_ترين_يك` | `asebind.model.train.ece` | دالة |
| `اسيبيند_موديل_فيتوريس_بويلد` | `asebind.model.features.build` | دالة |
| `اسيبيند_موديل_فيتوريس_تف_فيتوريس` | `asebind.model.features.tf_features` | دالة |
| `اسيبيند_موديل_فيتوريس_سواب` | `asebind.model.features.swap` | دالة |
| `اسيبيند_موديل_فيتوريس_فلانكس` | `asebind.model.features.flanks` | دالة |
| `اسيبيند_موديل_فيتوريس_كونتيكست` | `asebind.model.features.Context` | دالة |
| `اسيبيند_موديل_فيتوريس_ويث_اليل` | `asebind.model.features.with_allele` | دالة |
| `اسيبيند_موديل_كلاسيفير_بيندينج_موديل` | `asebind.model.classifier.BindingModel` | دالة |
| `اسيبيند_موديل_كلاسيفير_بيندينج_موديل_بريديكت_بروبا` | `asebind.model.classifier.BindingModel.predict_proba` | دالة |
| `اسيبيند_موديل_كلاسيفير_بيندينج_موديل_بريديكت_راو` | `asebind.model.classifier.BindingModel.predict_raw` | دالة |
| `اسيبيند_موديل_كلاسيفير_بيندينج_موديل_حمّل` | `asebind.model.classifier.BindingModel.load` | دالة |
| `اسيبيند_موديل_كلاسيفير_بيندينج_موديل_ساف` | `asebind.model.classifier.BindingModel.save` | دالة |
| `اسيبيند_موديل_كلاسيفير_بيندينج_موديل_فيت` | `asebind.model.classifier.BindingModel.fit` | دالة |
| `اسيبيند_موديل_كلاسيفير_كاليبراتور` | `asebind.model.classifier.Calibrator` | دالة |
| `اسيبيند_موديل_كلاسيفير_كاليبراتور_فيت` | `asebind.model.classifier.Calibrator.fit` | دالة |
| `اسيبيند_موديل_كلاسيفير_ينكود` | `asebind.model.classifier.encode` | دالة |
| `اسيبيند_موديل_كونتيكست_تير` | `asebind.model.context.tier` | دالة |
| `اسيبيند_موديل_كونتيكست_حمّل_كونتيكست` | `asebind.model.context.load_context` | دالة |
| `اسيبيند_موديل_كونتيكست_حمّل_موتيفس` | `asebind.model.context.load_motifs` | دالة |
| `اسيبيند_موديل_كونتيكست_ونيبروت_سيمبولس` | `asebind.model.context.uniprot_symbols` | دالة |
| `اسيبيند_موديل_وثير_موتيفس_بويلد` | `asebind.model.other_motifs.build` | دالة |
| `اسيبيند_موديل_وثير_موتيفس_رو_فيتوريس` | `asebind.model.other_motifs.row_features` | دالة |
| `اسيبيند_موديل_وثير_موتيفس_سكان_سنبس` | `asebind.model.other_motifs.scan_snps` | دالة |
| `اسيبيند_موديل_وثير_موتيفس_سكانير` | `asebind.model.other_motifs.Scanner` | دالة |
| `اسيبيند_موديل_وثير_موتيفس_سكانير_بيست_لب` | `asebind.model.other_motifs.Scanner.best_lp` | دالة |
| `اسيبيند_هابلوتيب_سكوريس` | `asebind.haplotype.scores` | دالة |
| `اسيبيند_هابلوتيب_كومبار` | `asebind.haplotype.compare` | دالة |
| `اسيبيند_هابلوتيب_كونتريبوتيونس` | `asebind.haplotype.contributions` | دالة |
| `اسيبيند_يو_فاريانتس_اقرأ_فاريانتس` | `asebind.io.variants.read_variants` | دالة |
| `اسيبيند_يو_فاريانتس_بويلد_تشيك` | `asebind.io.variants.build_check` | دالة |
| `اسيبيند_يو_فاريانتس_تشيك_اليليس` | `asebind.io.variants.check_alleles` | دالة |
| `اسيبيند_إعداد_ENV_بريفيكس` | `asebind.config.ENV_PREFIX` | ثابت |
| `اسيبيند_إعداد_افتراضي_ساورك` | `asebind.config.DEFAULT_SOURCE` | ثابت |
| `اسيبيند_بريديكت_CALL_MIN_P` | `asebind.predict.CALL_MIN_P` | ثابت |
| `اسيبيند_بينتشمارك_ريتيست_MIN_TF_ROWS` | `asebind.benchmark.retest.MIN_TF_ROWS` | ثابت |
| `اسيبيند_بينتشمارك_فيتوريس_P_FLOOR` | `asebind.benchmark.features.P_FLOOR` | ثابت |
| `اسيبيند_تولس_CLEAN_بيثون_ENV` | `asebind.tools.CLEAN_PYTHON_ENV` | ثابت |
| `اسيبيند_رونريكورد_ريكورد_NAME` | `asebind.runrecord.RECORD_NAME` | ثابت |
| `اسيبيند_ريساورسيس_فيتش_CHUNK` | `asebind.resources.fetch.CHUNK` | ثابت |
| `اسيبيند_ريساورسيس_فيتش_مانيفيست_2` | `asebind.resources.fetch.MANIFEST` | ثابت |
| `اسيبيند_موتيفس_بوم_BASES` | `asebind.motifs.pwm.BASES` | ثابت |
| `اسيبيند_موتيفس_بوم_SCALE` | `asebind.motifs.pwm.SCALE` | ثابت |
| `اسيبيند_موتيفس_بوم_بسيودو` | `asebind.motifs.pwm.PSEUDO` | ثابت |
| `اسيبيند_موديل_فيتوريس_FLANK` | `asebind.model.features.FLANK` | ثابت |
| `اسيبيند_موديل_فيتوريس_SITE_LP` | `asebind.model.features.SITE_LP` | ثابت |
| `اسيبيند_موديل_كونتيكست_يسكور_CACHE` | `asebind.model.context.ESCORE_CACHE` | ثابت |
| `اسيبيند_موديل_وثير_موتيفس_FLANK` | `asebind.model.other_motifs.FLANK` | ثابت |
| `اسيبيند_موديل_وثير_موتيفس_SITE_LP` | `asebind.model.other_motifs.SITE_LP` | ثابت |
