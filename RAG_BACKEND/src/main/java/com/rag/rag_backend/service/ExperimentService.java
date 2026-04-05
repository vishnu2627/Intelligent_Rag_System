package com.rag.rag_backend.service;




import com.rag.rag_backend.dto.ExperimentRequest;
import com.rag.rag_backend.dto.PipelineResultRequest;
import com.rag.rag_backend.entity.Experiment;
import com.rag.rag_backend.entity.PipelineResult;
import com.rag.rag_backend.repository.ExperimentRepository;
import com.rag.rag_backend.repository.PipelineResultRepository;
import lombok.RequiredArgsConstructor;
import org.springframework.stereotype.Service;
import com.fasterxml.jackson.databind.ObjectMapper;

import java.time.LocalDateTime;
import java.util.List;

@Service
@RequiredArgsConstructor
public class ExperimentService {

    private final ExperimentRepository experimentRepository;
    private final PipelineResultRepository pipelineResultRepository;

    public Experiment saveExperiment(ExperimentRequest request) {

        Experiment experiment = new Experiment();

        experiment.setQuestion(request.getQuestion());
        experiment.setBestPipeline(request.getBestPipeline());
        experiment.setReason(request.getReason());
        experiment.setBestMetrics(request.getBestMetrics());

        experiment = experimentRepository.save(experiment);

        for (PipelineResultRequest p : request.getPipelines()) {

            PipelineResult result = new PipelineResult();

            result.setPipelineName(p.getPipeline());
            result.setChunkSize(p.getChunk_size());
            result.setLatency(p.getLatency_seconds());
            result.setScore(p.getScore());
            result.setEmbeddingModel(p.getEmbedding_model());
            result.setSearchType(p.getSearch_type());



            result.setMetrics(p.getMetrics());
            result.setExperiment(experiment);



            pipelineResultRepository.save(result);

        }

        return experiment;
    }
    public List<Experiment> getAllExperiments() {
        return experimentRepository.findAll();
    }
    public List<Object[]> getLeaderboard() {
        return pipelineResultRepository.getLeaderboard();
    }
}