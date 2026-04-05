package com.rag.rag_backend.dto;



import lombok.Data;
import java.util.List;

@Data
public class ExperimentRequest {

    private String question;

    private String bestPipeline;

    private List<PipelineResultRequest> pipelines;
    private String reason;
    private String bestMetrics;
}