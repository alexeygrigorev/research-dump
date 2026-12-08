# Независимая оценка Astra

## Какую программу обновляем

### Вывод

На 5 декабря 2026 года ближайший набор заявлен на 18 января 2027 года. Базовая линия для решения — дерево курса `514e144` от 4 декабря, семь модулей, проект и черновики домашних заданий. [Репозиторий на дату проверки](https://github.com/DataTalksClub/data-engineering-zoomcamp/tree/514e144712757e15e54072ccb2c209e2e42fbc2e) · [Манифест набора](https://github.com/DataTalksClub/data-engineering-zoomcamp/blob/514e144712757e15e54072ccb2c209e2e42fbc2e/cohorts/2027/cohort.yaml)

### Что проверено

- M1 содержит Docker, Postgres и Terraform/GCP. M2 на 2027 год разрешает любой оркестратор, опубликованный материал Kestra вынесен в предыдущую редакцию. M2 требует загрузить семь месяцев 2021 года для двух сервисов такси. [M1](https://github.com/DataTalksClub/data-engineering-zoomcamp/tree/main/01-docker-terraform) · [M2](https://github.com/DataTalksClub/data-engineering-zoomcamp/blob/main/02-workflow-orchestration/README.md) · [Задание M2](https://github.com/DataTalksClub/data-engineering-zoomcamp/blob/main/cohorts/2027/homework/02-workflow-orchestration/homework.md)
- M3 включает BigQuery, оптимизацию чтения, ML и публикацию модели через TensorFlow Serving. Задание зависит от GCS, создания внешней и нативной таблиц и специфических оценок сканирования. M4 уже имеет локальный путь dbt Core + DuckDB и облачный dbt + BigQuery. M5 уже использует DuckDB в задании Bruin. Bruin указан как спонсор 2027 года. [M3](https://github.com/DataTalksClub/data-engineering-zoomcamp/blob/main/03-data-warehouse/README.md) · [Задание M3](https://github.com/DataTalksClub/data-engineering-zoomcamp/blob/main/cohorts/2027/homework/03-data-warehouse/homework.md) · [M4](https://github.com/DataTalksClub/data-engineering-zoomcamp/blob/main/04-analytics-engineering/README.md) · [Задание M5](https://github.com/DataTalksClub/data-engineering-zoomcamp/blob/main/cohorts/2027/homework/05-data-platforms/homework.md) · [Спонсор](https://github.com/DataTalksClub/data-engineering-zoomcamp#sponsors)
- M6 — Spark SQL, joins/shuffles, RDD, работа с GCS, Dataproc и BigQuery. Старое установочное видео показывает Spark 3.0.3, письменная инструкция ведёт на 4.x. В кратком описании M7 перечислены Kafka Streams, KSQL и Avro, тогда как текущий практикум ведёт от Redpanda и Python до PyFlink, event time и PostgreSQL. [M6](https://github.com/DataTalksClub/data-engineering-zoomcamp/tree/main/06-batch) · [Установка Spark](https://github.com/DataTalksClub/data-engineering-zoomcamp/blob/main/06-batch/03-installing-spark.md) · [M7](https://github.com/DataTalksClub/data-engineering-zoomcamp/blob/main/07-streaming/README.md) · [Краткая программа](https://github.com/DataTalksClub/data-engineering-zoomcamp#2027-syllabus)
- Задания M4, M6 и M7 требуют разных версий исходных данных. M4 указывает зафиксированные данные 2019–2020 из-за возможных изменений у поставщика. M6 использует yellow за ноябрь 2025, M7 — green за октябрь 2025. Для итогового проекта NYC Taxi запрещён, требуется свой набор, возможен batch или stream. По действующей шкале за локальную инфраструктуру дают 0/4, максимум за DWH связан с partitioning и clustering. [M4](https://github.com/DataTalksClub/data-engineering-zoomcamp/blob/main/cohorts/2027/homework/04-analytics-engineering/homework.md) · [M6](https://github.com/DataTalksClub/data-engineering-zoomcamp/blob/main/cohorts/2027/homework/06-batch/homework.md) · [M7](https://github.com/DataTalksClub/data-engineering-zoomcamp/blob/main/cohorts/2027/homework/07-streaming/homework.md) · [Проект](https://github.com/DataTalksClub/data-engineering-zoomcamp/blob/main/projects/README.md) · [Шкала когорты](https://github.com/DataTalksClub/data-engineering-zoomcamp/blob/main/cohorts/2027/review_criteria/de-zoomcamp-project.yaml)

### Предлагаемый порядок

1. **M1–M2.** Оставить SQL, контейнеры, Terraform и свободу выбора оркестратора. Дать новичку один поддерживаемый локальный пример. Зафиксировать файлы с контрольными суммами, оговорить типы, временную зону, уникальность и правила повторной загрузки. Ученик загружает две партии, повторяет вторую и получает прежний итог.
2. **M3.** Переписать внутри существующей недели. На одинаковом наборе сравнить чтение сырых Parquet, типизированную аналитическую таблицу DuckDB со стабильной схемой и два опубликованных снимка Iceberg. Попросить восстановить вчерашний отчёт после исправления данных и объяснить, чем обеспечена воспроизводимость. В освободившееся за счёт BQML и TensorFlow Serving время разобрать OLTP/OLAP, колоночное чтение и расположение данных. Дать короткий факультатив BigQuery на публичной таблице с dry run и оценкой стоимости.
3. **M4–M5.** Выход M3 — документированный источник для существующей dbt-витрины. Обязательные навыки M4 — гранулярность, факты/измерения, тест уникальности, сверка суммы. В Bruin предложить сбой и восстановление той же поставки, проверку качества и lineage. Так повторная сборка DAG имеет отдельную учебную цель.
4. **M6–M7.** Spark объясняет shuffle, перекос и выбор join, затем записывает одну историческую партию в Iceberg. Flink обрабатывает следующие события с той же схемой, студент видит задержавшееся событие, checkpoint и результат перезапуска. В первую итерацию достаточно одного готового упражнения на чтение итога в DuckDB, а запись из Flink в общий каталог можно пилотировать с преподавателем. Архивировать разбор низкоуровневого RDD и опциональный BigQuery-коннектор для сохранения бюджета времени.
5. **Проект.** Два допустимых устройства аналитического слоя, управляемое DWH или открытая таблица с SQL-витриной. За эквивалентное обоснование выбора, предсказуемый результат повтора загрузки и доказательство пропуска лишних данных давать эквивалентные баллы. Отдельно решить, остаётся ли облако самостоятельным учебным результатом. Для полностью локального маршрута заменить облачные баллы на воспроизводимое развёртывание и описание переноса в облако. Применить одновременно в тексте проекта и в файле критериев.

### Ограничение

Из опубликованных источников понятна программа и черновики. Завершение каждого блока и затраты времени студентов по платформам не измерялись.

## Как выбрать архитектуру

### Вывод

Поддержать архитектурную идею связать batch и streaming через общее хранилище и сделать DuckDB основой обязательных SQL-упражнений. Для общего каталога предложить Polaris в практикуме после знакомства со Spark. Встроенный аналитический движок даёт локальное выполнение запросов, файлы Parquet задают физический формат, Iceberg задаёт снимки и структуру таблицы, а каталог разрешает имя таблицы в актуальные метаданные. Преподаватель может показать, как эти роли сочетаются в управляемом сервисе. [PyIceberg](https://py.iceberg.apache.org/) · [Iceberg reliability](https://iceberg.apache.org/docs/latest/reliability/) · [Polaris](https://polaris.apache.org/guides/quickstart/)

### Что проверено

- PyIceberg показывает локальный пример с SQLite-каталогом и файловой системой без отдельного сервиса. DuckDB умеет читать Iceberg напрямую и работать через REST-каталог. Нужны совместимые версии движка и расширения. [PyIceberg](https://py.iceberg.apache.org/) · [DuckDB Iceberg](https://duckdb.org/docs/1.4/core_extensions/iceberg/overview) · [DuckDB REST catalogs](https://duckdb.org/docs/1.4/core_extensions/iceberg/iceberg_rest_catalogs)
- Стартовый пример Polaris поднимает каталог, учётную запись и объектное хранилище через Compose. В демонстрации метаданные каталога находятся в памяти. Для задания, продолжающегося через неделю, нужен проверенный вариант с постоянным хранилищем каталога либо повторяемое создание исходного состояния. [Polaris Quickstart](https://polaris.apache.org/guides/quickstart/) · [Polaris guides](https://polaris.apache.org/guides/)
- BigQuery Sandbox позволяет работать с публичными данными без карты и платёжного аккаунта. У управляемого сервиса есть отдельные учебные результаты, включая расчёт оплаты по объёму чтения и управление выделенной вычислительной мощностью. [Sandbox](https://docs.cloud.google.com/bigquery/docs/sandbox) · [Расчёт затрат](https://docs.cloud.google.com/bigquery/docs/best-practices-costs)

### Предлагаемое решение

- Для M3 подготовить два локальных снимка Iceberg с переносимыми ссылками или скрипт, создающий их на месте. Студент проверяет оба состояния в DuckDB. DuckDB и Parquet без метаданных таблицы подходят для демонстрации lake и OLAP, но не дают Iceberg-снимков.
- Для M6–M7 выделить один REST-каталог Polaris с постоянными метаданными и одно S3-совместимое хранилище. Проиграть отдельно batch и поток на соседних диапазонах данных. Хранить неизменяемые события с `event_id`; исправление может быть отдельным версионированным событием. Дедупликацию по предметному ключу и выбор последней версии показать в витрине. В TLC нет гарантированного уникального ID поездки в используемом учебном контракте, поэтому для управляемого примера идентификаторы стоит назначить при подготовке fixture (например, стабильный ID исходной строки в конкретной версии набора).
- Второй способ связать темы — переписать streaming на Spark Structured Streaming. Это сокращает число движков, но потребует замены готовых упражнений про event time, окна и поздние события в PyFlink. Для текущего набора сохранить материал M7 и ограничиться новым sink или демонстрацией. У Spark при потоковом **чтении** Iceberg по умолчанию обрабатываются append-снимки, а overwrite/delete требуют другого решения. Для учебного примера поток можно читать из Kafka и писать в Iceberg. [Spark Structured Streaming + Iceberg](https://iceberg.apache.org/docs/latest/spark-structured-streaming/)

### Ограничение

В этом исследовании не поднимался общий стек. Утверждение о совместной работе конкретных образов, расширений, каталогов и настроек требует пилота со сборкой на двух архитектурах.

## Что поручить автору пилота

### Вывод

Зафиксировать один измеримый результат. После загрузки исторических данных и повторного запуска обработчика на помеченном диапазоне событий отчет по дням и зонам в DuckDB совпадает с контрольной таблицей, а запрос к старому снимку по-прежнему даёт исходный ответ.

### Что проверено

- Учебный Flink использует образ 2.2.0, Java 17 и отдельный Dockerfile для ARM64. Iceberg 1.12.0 указывает поддержку Flink 2.2, артефакт опубликован в Maven. Один совместимый номер версии ещё не подтверждает работоспособность всего практикума. [Учебный Dockerfile](https://github.com/DataTalksClub/data-engineering-zoomcamp/blob/main/07-streaming/code/Dockerfile.flink) · [ARM64](https://github.com/DataTalksClub/data-engineering-zoomcamp/blob/main/07-streaming/code/Dockerfile_ARM64.flink) · [Iceberg 1.12.0](https://iceberg.apache.org/blog/apache-iceberg-1.12.0-release/) · [Maven](https://repo.maven.apache.org/maven2/org/apache/iceberg/iceberg-flink-runtime-2.2/)
- У Flink Iceberg sink есть гарантии exactly-once для поддерживаемой схемы выполнения. Это отдельное свойство от дедупликации события, которое источник законно прислал дважды. При частых записях таблица также накапливает маленькие файлы и снимки, что полезно показать перед обсуждением обслуживания. [Flink writes](https://iceberg.apache.org/docs/latest/flink-writes/) · [Iceberg maintenance](https://iceberg.apache.org/docs/latest/maintenance/)

### Приёмка

1. Маленький зафиксированный набор, ожидаемый результат и контрольные суммы. Развести историческую партию, позднюю запись и повтор одного события. Сохранить ожидаемый результат и для текущего, и для предыдущего снимка.
2. Зафиксировать версию Java, Spark/Scala и соответствующий Iceberg runtime, Flink и его connector, DuckDB и расширение, образ Polaris. Отдельно проверить URI и доступность файлов внутри контейнеров и из клиентского процесса.
3. Проверить на чистой Windows/WSL2, на ARM64 и на Linux. Замерить холодную установку, скачиваемый объём, пиковую память и время до первого запроса. Для M3 опубликовать вариант, которому достаточно одного Python-процесса и локальных файлов. Для многосервисного примера дать запуск по этапам и восстановление с готового состояния.
4. Поправить README, диаграмму 2027, инструкции, оцениваемые вопросы и ответы под новый набор, пути к заданиям и критерии проекта. Список инструментов в краткой программе M7 и ссылки из задания уже расходятся с текущим деревом. [Задание M7](https://github.com/DataTalksClub/data-engineering-zoomcamp/blob/main/cohorts/2027/homework/07-streaming/homework.md) · [Код M7](https://github.com/DataTalksClub/data-engineering-zoomcamp/tree/main/07-streaming/code)

### Ограничение

Для решения о переводе Polaris в обязательную программу остаётся измерить реальную поддержку — сколько начинающих самостоятельно выполняют восстановление, сколько времени тратят и где требуется помощь.
