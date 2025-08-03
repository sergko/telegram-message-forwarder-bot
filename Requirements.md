# Overview
based on python project https://github.com/sergko/telegram-message-forwarder-bot as public repo.
need to make requirements for AI to update code.

# My thoughts
I need at first investigate what this code features are.
Please do this and shortly describe in \_docs folder as ADR using numbering schema below:

## 1. Numbering Scheme

The numeric prefixes are organized by domain to group related decisions:

- **`0xxx`**: Project & Process
- **`1xxx`**: Provisioning & Orchestration
- **`2xxx`**: Core Infrastructure (Kubernetes, GitLab, etc.)
- **`3xxx`**: Application & Platform Services (Logging, Storage, etc.)
- **`4xxx`**: Databases (MySQL, etc.)
- etc

## 2. main feature ideas
- I guess in code there is some kind of feature based on Readme.md when some content is able to be copied from some source chat or channel to some other chat or channel.
- I see this is useful but not enough for my tasks.
- I need ability to run this code  by schedule of may be later by request e.g. to AWS lyamda or similar.
- Let's concentrate now on manual run.
- Need to think about modules or modular structure if this single instance could be run e.g. in different modes based on initial parameters if we would like to move to more complex flows using e.g. n8n.io etc.

### 2.1. Source
- here it's important to be able to work with list of sources.
- At the beginning we are talking about several Telegram channels to make basic functionality.
- Further we will work potentially with dozens or maybe hundreds of such sources.
- Potentially finally web sources could be analyzed too but it's not a fact that directly because may be some AI tool e.g. inside some workflow even over n8n.io or similar could be used.

### 2.2. Destination
- For now I see that it could be some private telegram channel or may be telegram group with sub-groups - let's think about proc/cons later based on overall idea.
- I plan to have there some structure in destination channel/group etc for easy finding what I need.

### 2.3. Operations and manipulations with data
The most interesting part and I would guess it's something totally absent in source code now.
I need to be able mark all content from source to be able do next:
- I need to filter something interesting from all other
- I want to push data to destination in summarized format like a topic in MS Teams channel when new comment sort whole topic to latest place.
- I want to have topics based on source content when 1st message in topic is summarized based on all content about this topic that was marked accordingly.
- I think all source content like comments could be added in chronological sequence as comment in corresponding topic with link to source from where it is
- may be later we could introduce some main or best sources to sort that comment when in top position could be added comments from that sources with some specific mark e.g. whitelisted, or favorite etc and all other could follow next.
- need to clarify if telegram allows to make such kind operations using some operations like insert before of after or similar but if not - potentially all comments should be read and stored e.g. in some buffered variable and then whole thread of the topic could be rebuilt according updated flow, sort according rules etc.
- I'm interesting to see something divided by days. This means e.g. each midnight there could be posted any kind of topic message about new gay - this would help to scroll and search the most actual or even historical data
- each original content with specific mark from some whitelist creates new topic as summarized information
- I would guess when new content for the same topic could appear on some source that would cause update of initially created summarized topic.
- let's add at the beginning of each updated edit at the beginning of updated portion of data I guess time in "[]" e.g. "[15:45]:  here is just some new summarized text according new content" 
- I would guess there could be some update that should overlap with exiting or even be like an opposite from different sources. In such cases if possible I would mark such text - e.g. older with red and later with green if this is supported by telegram. If not - please suggest other ways - that could strikethrough text, some brackets or other. 

### 2.4. Logging
- I would think that all content that is out of marked as favorite or interested topics need to be logged here.
- need to manage somehow repeating of the same content analyzing to prevent duplications etc and non-necessary compute resource loading. 
- I would guess we could use some metric data or metadata and store it in this logging channel (or log file may be at the beginning) that will show about last time code was run and read all sources in time windows starting from that time up to now.
- I would guess this is something should be executed at first when this code start to run like add timestamp right now to log, and then read something previous state and work in read in this time window (because actual time could grow and some data could appear on some channel from bottom of source list and in result it could be processed 2 times that redundant).
- need to check during content reading even during this timewindow that new content that was read was not published to destination to corresponding topic already - and if found - just skipped.
- Need to clarify what time is used on source because it could be or time for creation or edit of message in source.
- need to check if previously added message in source corresponding to what was forwarded to interesting topic as comment and is still present and exactly the same without changes. if it changed or removed - need to add to corresponding comment in destination comment corresponding mark and make edit of content with time mark. 
- The same is required to do with content in topic itself if that change has influence to summarized content in topic or skip if not.

### 2.5. Users and Authentication
- this could be investigated later when main features could work already and this code could work externally like AWS Lyamda etc - that means that some other users cold register that own user with own preferences etc

### 2.6. Bot configuration per user
corresponding to 2.5.
for now without details - it's for later

### 2.7. Database
when Users feature for AWS Lyamda will be started need to clarify if database is best solution of some kind of config file under encryption is the best, or may be some secret manager is right for this

### 3. Documentation
In addition to \_docs/<ADRs> I would think about some documentation about product and features in simple easy manner e.g.  in README.MD etc and manuals near how to make it up and running locally and later on AWS Lyamda
I would expect to collect some really usefull links to external manuals about all necessary configuration steps too, e..g how to create telegram chat/group/channel/bot etc.


Before introducing of anything let's discuss in details what and how we plan to do in step by step mode.
During implementation need to follow all best practices and not only for development but for security and devops too.
Try to be simple with enough comment in code but mostly details in ADR. 
Need start with asserts only required and critical pieces.
Before actual start - please check if anything similar is present in web and especially on github.
Based on best practices during finalizing requirements at first please review and suggest some ideas and potential improvements that I could probably forget or miss.