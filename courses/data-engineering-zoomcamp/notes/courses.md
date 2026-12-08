# Курсы по современному Data Engineering

## Какие программы можно сравнить с Zoomcamp

### Takeaway

Публичные программы, проверенные 5 декабря 2026 года, дают три основных примера учебного дизайна: общий курс по жизненному циклу данных, практический трек выбранной платформы и продвинутый практикум lakehouse и потока.

### Cited Findings

| Программа | Практика, которую можно проверить по официальным источникам | Что она даёт для сравнения |
|---|---|---|
| **DeepLearning.AI, Data Engineering Professional Certificate, Joe Reis + AWS** | Четыре курса по жизненному циклу. Лабы и технические проверки в AWS/Vocareum. Среди инструментов S3, Glue, Kinesis, Redshift. Акцент на сбор требований, архитектуру, оркестрацию, работу с batch и stream и выдачу данных потребителю. Публично видны программа и описание лабораторных. | Пример единой задачи с потребителем данных и архитектурными решениями. [Программа](https://www.deeplearning.ai/specializations/data-engineering) · [Описание лабораторных AWS](https://aws.amazon.com/blogs/aws/data-engineering-professional-certificate-new-hands-on-specialization-by-deeplearning-ai-and-aws/) |
| **IBM Data Engineering Professional Certificate** | Большая программа с SQL/Python, PostgreSQL и другими СУБД, Airflow, Kafka и Spark. Официальное задание капстоуна описывает роль junior DE: первая аналитическая платформа, ежедневная инкрементальная загрузка из MySQL в PostgreSQL, оркестрация в Airflow, аналитическое хранилище и дашборд. Spark появляется отдельным шагом. | У маленькой учебной задачи есть реальный заказчик, расписание и работающий выход. Полезно показать операционную БД как источник, даже когда DuckDB используется для анализа. [Сертификат](https://www.coursera.org/professional-certificates/ibm-data-engineer/) · [Описание заданий капстоуна](https://www.coursera.org/learn/data-enginering-capstone-project) |
| **DataExpert.io, Data Engineering Mastery** | Страница показывает 49 уроков и 6 заданий. Видны пары lecture/lab по dimensional/fact modeling в Iceberg, SCD и идемпотентности, качеству в Airflow, unit/integration testing Spark, Kafka и Flink, Trino и SQL. Текст всех заданий без записи не проверен. | В открытом формате таблиц изучаются моделирование, дедупликация и тесты. Spark служит упражнению в тестировании и производительности. [Подробная программа](https://www.dataexpert.io/program/data-engineering-mastery-course) |
| **Udacity, Data Engineering with AWS** | Открытая страница на момент проверки помечена «Updated: Nov 24, 2026». Объявлены четыре проекта с профессиональной проверкой: моделирование PostgreSQL/MongoDB/Neo4j, Redshift ETL, Spark ETL и CDC с Iceberg, событийный DAG Airflow с S3/Glue/Iceberg/Athena. Программа также упоминает управляемый Airflow MWAA. | Один маршрут показывает и managed warehouse (Redshift), и открытые таблицы (Iceberg). В рекламе упражнений есть конкретные выходы и внешняя проверка. [Текущая страница и проекты](https://www.udacity.com/course/data-engineering-with-aws--nd027) |
| **Databricks, Data Engineering with Databricks** | Lakeflow Connect и Jobs, Spark Declarative Pipelines, data quality expectations, scheduling, event logging, AUTO CDC для SCD 1/2, Unity Catalog. Провайдер описывает pytest-тесты PySpark и интеграционные проверки pipelines/jobs. Публичный syllabus и отдельная страница обучения документируют наличие лабораторных. | Продолжение после основ курса, когда нужно попробовать распределённый движок, управляемое исполнение и жизненный цикл разработка → деплой → наблюдение. [Программа](https://www.databricks.com/training/catalog/data-engineering-with-databricks-911) · [Вводный курс с перечислением лабораторных](https://customer-academy.databricks.com/learn/course/external/view/elearning/2469/GetStartedwithDatabricksforDataEngineering) |
| **Microsoft Fabric, DP-700** | Это карта навыков экзамена. 30–35% официального плана отведено monitoring/optimization. Есть version control и deployment pipelines, уровни контроля доступа, full/incremental/streaming, обработка дублей и опоздавших данных, алерты и диагностика отказов. | Проценты отражают объём эксплуатационных навыков в экзамене. [Официальный study guide](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/dp-700) |
| **Confluent, From Batch to Streaming + Apache Iceberg** | В 16-модульной программе видны задачи создать Kafka topic, преобразовать поток Flink, открыть события как Iceberg через управляемый Tableflow. Отдельный курс Iceberg публикует полноценное локальное упражнение с Docker, Spark, REST catalog и object storage, затем schema/partition evolution, time travel и maintenance. | Прямой аналог идеи связать batch и streaming через общее хранилище с другим способом публикации таблиц. Локальная лабораторная Iceberg и облачное упражнение Tableflow существуют как разные маршруты. [Программа](https://developer.confluent.io/courses/data-engineering/overview/) · [Tableflow exercise](https://developer.confluent.io/courses/data-engineering/exercise-tableflow/) · [Локальная лабораторная Iceberg](https://developer.confluent.io/courses/apache-iceberg/hands-on-exercise-catalog/) |
| **TheDataScientist, Modern Data Engineering on Your Laptop** | Сайт автора показывает DuckDB/dbt/Dagster, Python-ингест, staging/marts, проверки, lineage, расписания и backfill. Практика «намеренно сломать» incremental model описана подробно. Companion-описание архитектуры доступно, исходный репозиторий по его ссылке не открылся, поэтому работоспособность не подтверждена. | Автор указывает ограничение примера одним процессом записи и отсутствие практики secrets, сетевых политик и доступа. Пошаговое руководство DuckDB с Meltano, dbt и Superset доступно с 2022 года. [Программа](https://thedatascientist.me/courses/modern-data-engineering-on-your-laptop) · [Описание проекта](https://thedatascientist.me/projects/laptop-data-platform) · [Пошаговое руководство DuckDB](https://duckdb.org/2022/10/12/modern-data-stack-in-a-box) |

### Inferences

- Топ-4 для короткой версии сравнения: DeepLearning.AI (жизненный цикл и требования), DataExpert (глубина практики), Udacity или Databricks (облачное исполнение), Confluent (практический пример связи потоковой обработки и Iceberg).
- У Zoomcamp уже есть открытый формат, оцениваемые домашние задания и peer-reviewed project. Предлагаемые новые задания можно оценивать как инженерное поведение пайплайна без изменения формата обучения. [Программа Zoomcamp](https://github.com/DataTalksClub/data-engineering-zoomcamp/blob/514e144712757e15e54072ccb2c209e2e42fbc2e/README.md)

### Gaps

- Закрытые лабораторные не выполнялись. Публичные программы подтверждают содержание и объявленный формат проверки. Данных об успеваемости, найме выпускников или сравнительной эффективности нет.
- Сравнение целенаправленное. Частоту инструментов среди этих программ нельзя превращать в доли рынка.

## Что взять из этих программ

### Takeaway

В этих источниках самая заметная надстройка над существующим Zoomcamp — довести пайплайн до эксплуатации. Учебная задача должна проверять результат, ограничения доступа, мониторинг и восстановление. Spark оправдан там, где он даёт видеть распределённое выполнение, тестировать его и принимать решение о масштабе.

### Cited Findings

- DataExpert учит тестам Spark и качеству в Airflow. Databricks публично включает pytest, интеграционную проверку, event logs, отслеживание зависимостей и деплой. Microsoft отводит значительную часть карты навыков мониторингу, алертам и исправлению сбоев. [DataExpert](https://www.dataexpert.io/program/data-engineering-mastery-course) · [Databricks](https://www.databricks.com/training/catalog/data-engineering-with-databricks-911) · [Microsoft](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/dp-700)
- IBM начинает с моделирования и небольшой ежедневной инкрементальной загрузки. Локальный проект TheDataScientist намеренно ломает incremental-key. У Udacity и Databricks Spark фигурирует в более поздних лабораторных на lakehouse и больших данных. [IBM capstone](https://www.coursera.org/learn/data-enginering-capstone-project) · [Локальный проект](https://thedatascientist.me/projects/laptop-data-platform) · [Udacity](https://www.udacity.com/course/data-engineering-with-aws--nd027) · [Databricks](https://www.databricks.com/training/catalog/data-engineering-with-databricks-911)
- Ещё один новый курс Confluent Building a Streamhouse заявляет Postgres → Debezium → Kafka → Flink → Iceberg, governance и практику восстановления, но на дату проверки опубликованное продолжение обозначено «Coming Soon». Фактическим действующим компаратором следует считать From Batch to Streaming и опубликованные Iceberg labs. [Страница упражнения](https://developer.confluent.io/courses/data-engineering/exercise-tableflow/) · [План Building a Streamhouse](https://developer.confluent.io/courses/streamhouse/capturing-change-once/)
- Databricks Free Edition позволяет пробовать Lakeflow в serverless-среде, но ограничивает compute и доступные функции. Коннекторы Lakeflow к базам данных с CDC не поддерживаются. Бесплатный факультатив можно проектировать на учебных данных, с осознанным выбором поддерживаемой функции. [Free Edition](https://docs.databricks.com/aws/en/getting-started/free-edition) · [Ограничения](https://docs.databricks.com/aws/en/getting-started/free-edition-limitations)
- DuckLabs присоединился к AWS. DuckDB и DuckLake по заявлениям команды сохраняют лицензию, управление и roadmap. AWS 2 декабря уже называет команду частью AWS и DuckDB open-source проектом. Cloud-аккаунт как зависимость локального занятия из этого не следует. [DuckDB](https://duckdb.org/2026/08/26/ducklabs-to-join-aws) · [AWS](https://aws.amazon.com/blogs/aws/aws-helps-agents-do-more-with-your-data/)

### Inferences

- Превратить Zoomcamp из цепочки установок в учебную смену data engineer: студент получает тикет потребителя, определяет метрику и ожидаемую свежесть, выпускает обновление, обнаруживает неверные данные, восстанавливает период и фиксирует проверяемые признаки исправления. Это заимствует учебные задачи без платформенной сложности.
- AI может остаться демонстрацией надёжной подачи актуальных данных потребителю. У DataExpert и Confluent этот сюжет отдельный или явно связан с платформой. [DataExpert Mastery](https://www.dataexpert.io/program/data-engineering-mastery-course) · [Confluent outline](https://developer.confluent.io/courses/streamhouse/capturing-change-once/)

### Gaps

- По этим источникам нет надёжного порога объёма данных, после которого DuckDB надо менять на Spark. Диск, память, параллелизм, SLA и нагрузка на общий каталог зависят от задачи.
- Список учебных технологий не оценивает распространённость требований вакансий. Для этого используется отдельная выборка работодателей.

## Как применить к Data Engineering Zoomcamp 2027

### Takeaway

Построить обязательный локальный маршрут до одного воспроизводимого проекта. Параллельно дать один короткий переносимый практикум на S3 или в Databricks, где студент видит IAM, одно облачное исполнение и его наблюдаемость. Расширенный Spark/Iceberg/Flink практикум продолжает тот же поток данных.

### Cited Findings

- В текущем Zoomcamp уже преподаются Terraform, оркестрация с выбором инструмента, dbt Core с DuckDB, Spark и PyFlink. Домашнее задание по складу требует GCS и BigQuery, а локальный проект получает 0 в категории Cloud. В максимуме рубрики для DWH явно указан partitioning и clustering. Проектный README предлагает тесты/CI как необязательное продолжение. [Программа](https://github.com/DataTalksClub/data-engineering-zoomcamp/blob/514e144712757e15e54072ccb2c209e2e42fbc2e/README.md) · [Домашняя работа 3](https://github.com/DataTalksClub/data-engineering-zoomcamp/blob/514e144712757e15e54072ccb2c209e2e42fbc2e/cohorts/2027/homework/03-data-warehouse/homework.md) · [Критерии проекта](https://github.com/DataTalksClub/data-engineering-zoomcamp/blob/514e144712757e15e54072ccb2c209e2e42fbc2e/cohorts/2027/review_criteria/de-zoomcamp-project.yaml) · [Проектный README](https://github.com/DataTalksClub/data-engineering-zoomcamp/blob/514e144712757e15e54072ccb2c209e2e42fbc2e/projects/README.md)

### Inferences

- **M1:** DuckDB до установки внешнего сервиса. Взять один файл, справочник, создать типизированный результат, выполнить группировку и написать Python CLI. PostgreSQL даёт практику соединения, транзакционного источника и набора прав, а позднее — источник CDC. Эти темы можно перенести в отдельную лабораторную. Git и один быстрый CI smoke test показать на том же репозитории.
- **M2:** оставить выбор инструмента, дать один поддерживаемый учебный маршрут Airflow. Обязательное поведение: API/файл, параметр периода, idempotent retry, один backfill и просмотр логов. Ограничения HTTP и изменение входной схемы можно показать на маленьком fixture с внешним API во второй неделе.
- **M3:** оставить переносимые навыки про колонночное хранение, модель стоимости скана и раскладки. Сравнить таблицу DuckDB, файловый Parquet, два снимка Iceberg на том же материале. Минимально объяснить storage/compute/catalog и один пример least privilege. Прежний BigQuery ML архивировать. Ручная настройка catalog/storage остаётся продвинутой. [Официальная лабораторная Iceberg как технический ориентир](https://developer.confluent.io/courses/apache-iceberg/hands-on-exercise-catalog/)
- **M4–5:** смысл M4 — гранулярность, факты/измерения и dbt-тесты. Смысл M5 — обнаружить проблему по метрике свежести/качеству, прочитать лог, исправить источник и воспроизводимо восстановить интервал. Продемонстрировать asset lineage на существующем Bruin. В проекте показать договор на одну таблицу, например тип поля и зерно.
- **M6:** Python + DuckDB для обработки изменившегося месяца через staging, quality check и транзакционную публикацию. Проверки: повтор сохранил результат, поломка оставила предыдущий снимок, исправление совпало с full refresh. Оставить один короткий Spark DataFrame/SQL lab для join и shuffle. В факультативе Spark пишет в Iceberg, второй движок читает ту же таблицу.
- **M7:** Flink и Kafka-совместимый брокер, один replay из checkpoint, одно позднее событие, сверка с batch. После основной практики возможен Postgres/Debezium CDC или Iceberg sink. Для первого релиза выбрать только одну лабораторную и проверить установку. [Ориентир Confluent](https://developer.confluent.io/courses/data-engineering/overview/)
- **Проект:** вес за cloud заменить на воспроизводимую поставку. Два равных маршрута, локальный и облачный. Доказательство: чистый клон, краткая документация, CI или явно запускаемые тесты, параметризованный backfill или проверенный stream replay, обоснование выбора хранилища и зафиксированный артефакт проверки.

### Gaps

- Нельзя обещать, что Polaris, Spark, Flink и DuckDB вместе поднимутся на всех ноутбуках до smoke test на Linux, ARM64 и WSL2. MVP должен проходить с локальными файлами, fixture и небольшим runtime.
- Данных о времени студентов на новых упражнениях пока нет. Пилотная метрика может быть временем до первого проверяемого результата и долей успешно выполненных recovery checks.
