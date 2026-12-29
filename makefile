PORT := 4440


serve: .envs
	@if lsof -i :$(PORT) >/dev/null 2>&1; then \
		echo ""; \
		echo "Jekyll may already be running."; \
		echo "Open http://localhost:$(PORT)"; \
		echo ""; \
		lsof -nP -iTCP:$(PORT) -sTCP:LISTEN; \
		exit 1; \
	fi
	bundle exec jekyll serve --port $(PORT) --source . --trace --destination docs

init:
	conda env create --prefix=./.envs/ --file environment.yml
	bash -c 'source $$(conda info --base)/etc/profile.d/conda.sh && conda activate ./.envs && bundle install'


generate-case-studies:
	python3 scripts/generate_case_studies_data.py

schedule-spring:
	python3 scripts/update_schedule.py --calendar config/spring_calendar.yml --schedule-dir Schedule
